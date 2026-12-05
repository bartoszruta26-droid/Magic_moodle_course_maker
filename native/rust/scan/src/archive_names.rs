//! Experimental validation of archive metadata names; no archive decoding or extraction.
use std::collections::BTreeSet;

pub const MAX_MEMBERS: usize = 100_000;
pub const MAX_NAME_BYTES: usize = 4096;
pub const MAX_TOTAL_NAME_BYTES: usize = 32 * 1024 * 1024;

#[derive(Debug, PartialEq, Eq)]
pub enum NameError { Limit, Unsafe, Duplicate, InvalidUtf8 }

/// Conservative portable subset of ZIP/TAR member names. Directory trailing slash
/// is permitted, but file/directory aliases are rejected. This is a preflight
/// only: the archive reader must independently check member type, link targets,
/// decompression budgets, checksums and collisions on the destination filesystem.
pub fn validate<'a>(names: impl IntoIterator<Item = &'a [u8]>) -> Result<usize, NameError> {
    let mut seen = BTreeSet::new();
    let mut files = BTreeSet::new();
    let mut total = 0usize;
    for raw in names {
        if seen.len() == MAX_MEMBERS || raw.len() > MAX_NAME_BYTES {
            return Err(NameError::Limit);
        }
        total = total.checked_add(raw.len()).ok_or(NameError::Limit)?;
        if total > MAX_TOTAL_NAME_BYTES { return Err(NameError::Limit); }
        let name = std::str::from_utf8(raw).map_err(|_| NameError::InvalidUtf8)?;
        let canonical = name.strip_suffix('/').unwrap_or(name);
        if canonical.is_empty() || name.contains('\\') || name.contains(':') ||
            name.chars().any(|c| c.is_control()) ||
            canonical.split('/').any(|part| part.is_empty() || part == "." || part == "..") {
            return Err(NameError::Unsafe);
        }
        if !seen.insert(canonical) { return Err(NameError::Duplicate); }
        if !name.ends_with('/') { files.insert(canonical); }
    }
    for name in &seen {
        for (index, _) in name.match_indices('/') {
            if files.contains(&name[..index]) { return Err(NameError::Unsafe); }
        }
    }
    Ok(seen.len())
}

#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn unicode_moodle_metadata_and_directory() {
        let names = ["moodle_backup.xml", "course/", "course/course.xml", "files.xml", "files/żółć"];
        assert_eq!(validate(names.iter().map(|s| s.as_bytes())), Ok(5));
    }
    #[test]
    fn dangerous_names() {
        for name in ["", "/", "/x", "../x", "a/../x", "./x", "a//b", "a\\b",
                     "C:/x", "a\0b", "a\nb", "a//"] {
            assert_eq!(validate([name.as_bytes()]), Err(NameError::Unsafe), "{name:?}");
        }
        assert_eq!(validate([&[0xff][..]]), Err(NameError::InvalidUtf8));
    }
    #[test]
    fn rejects_file_used_as_parent_in_either_order() {
        for names in [["a", "a/b"], ["a/b", "a"], ["a", "a/b/c/"], ["a/b/c", "a/b"]] {
            assert_eq!(validate(names.iter().map(|s| s.as_bytes())), Err(NameError::Unsafe));
        }
        assert_eq!(validate([b"a/".as_slice(), b"a/b".as_slice()]), Ok(2));
        assert_eq!(validate([b"a/b".as_slice(), b"a/".as_slice()]), Ok(2));
    }

    #[test]
    fn duplicates_and_limits() {
        assert_eq!(validate([b"a".as_slice(), b"a/".as_slice()]), Err(NameError::Duplicate));
        let long = vec![b'x'; MAX_NAME_BYTES + 1];
        assert_eq!(validate([long.as_slice()]), Err(NameError::Limit));
        let names: Vec<_> = (0..=MAX_MEMBERS).map(|i| format!("file-{i}")).collect();
        assert_eq!(validate(names.iter().map(|s| s.as_bytes())), Err(NameError::Limit));
    }
}
