//! Experimental bounded deduplication of already validated content identities.
//! Does not open paths, read media, calculate hashes or authorize deletion.
use std::collections::BTreeMap;
use std::io::BufRead;

const MAX_RECORDS: usize = 100_000;
const MAX_RECORD_BYTES: usize = 64;

#[derive(Debug, PartialEq, Eq)]
pub enum ManifestError { Io, TooMany, InvalidRecord, ConflictingSize, Overflow }

#[derive(Debug, PartialEq, Eq)]
pub struct ManifestStats {
    pub records: usize,
    pub unique: usize,
    pub logical_bytes: u64,
    pub unique_bytes: u64,
}

/// Input records: lowercase SHA-256, one ASCII space, decimal u64, LF.
/// Last LF is optional. Uses bounded line reads; input cannot grow a line
/// allocation without limit. Identical digest with differing size is invalid.
pub fn summarize(mut input: impl BufRead) -> Result<ManifestStats, ManifestError> {
    let mut seen: BTreeMap<[u8; 64], u64> = BTreeMap::new();
    let mut stats = ManifestStats { records: 0, unique: 0, logical_bytes: 0, unique_bytes: 0 };
    // 64 hex + separator + 20 decimal digits.
    let mut record = Vec::with_capacity(MAX_RECORD_BYTES + 22);
    loop {
        let buffer = input.fill_buf().map_err(|_| ManifestError::Io)?;
        if buffer.is_empty() {
            if !record.is_empty() { add(&record, &mut seen, &mut stats)?; }
            break;
        }
        let end = buffer.iter().position(|&b| b == b'\n');
        let take = end.map_or(buffer.len(), |i| i + 1);
        let body = if end.is_some() { take - 1 } else { take };
        if body > MAX_RECORD_BYTES + 21 - record.len() {
            return Err(ManifestError::InvalidRecord);
        }
        record.extend_from_slice(&buffer[..body]);
        input.consume(take);
        if end.is_some() {
            add(&record, &mut seen, &mut stats)?;
            record.clear();
        }
    }
    Ok(stats)
}

fn add(record: &[u8], seen: &mut BTreeMap<[u8; 64], u64>, stats: &mut ManifestStats)
    -> Result<(), ManifestError> {
    if stats.records == MAX_RECORDS { return Err(ManifestError::TooMany); }
    if record.len() < 66 || record.get(64) != Some(&b' ') ||
        !record[..64].iter().all(|b| b.is_ascii_digit() || (b'a'..=b'f').contains(b)) ||
        !record[65..].iter().all(u8::is_ascii_digit) {
        return Err(ManifestError::InvalidRecord);
    }
    let digest: [u8; 64] = record[..64].try_into().map_err(|_| ManifestError::InvalidRecord)?;
    let size = std::str::from_utf8(&record[65..]).map_err(|_| ManifestError::InvalidRecord)?
        .parse::<u64>().map_err(|_| ManifestError::InvalidRecord)?;
    stats.records += 1;
    stats.logical_bytes = stats.logical_bytes.checked_add(size).ok_or(ManifestError::Overflow)?;
    match seen.get(&digest) {
        Some(&previous) if previous != size => return Err(ManifestError::ConflictingSize),
        Some(_) => (),
        None => {
            seen.insert(digest, size);
            stats.unique += 1;
            stats.unique_bytes = stats.unique_bytes.checked_add(size).ok_or(ManifestError::Overflow)?;
        }
    }
    Ok(())
}

#[cfg(test)]
mod tests {
    use super::*;
    use std::io::BufReader;
    #[test]
    fn duplicates_and_chunk_boundaries() {
        let a = "a".repeat(64);
        let b = "b".repeat(64);
        let data = format!("{a} 10\n{a} 10\n{b} 7");
        assert_eq!(summarize(BufReader::with_capacity(3, data.as_bytes())),
            Ok(ManifestStats { records: 3, unique: 2, logical_bytes: 27, unique_bytes: 17 }));
    }
    #[test]
    fn malformed_conflict_and_overflow() {
        let a = "a".repeat(64);
        for data in [format!("{a} -1"), format!("{a} "), "x".repeat(1024), "\n".to_string()] {
            assert_eq!(summarize(data.as_bytes()), Err(ManifestError::InvalidRecord));
        }
        assert_eq!(summarize(format!("{a} 1\n{a} 2").as_bytes()), Err(ManifestError::ConflictingSize));
        assert_eq!(summarize(format!("{a} {}\n{a} {}", u64::MAX, u64::MAX).as_bytes()),
                   Err(ManifestError::Overflow));
    }
    #[test]
    fn exact_record_and_buffer_boundaries() {
        let digest = "f".repeat(64);
        let record = format!("{digest} {}", u64::MAX);
        for capacity in 1..=90 {
            for suffix in ["", "\n"] {
                let data = format!("{record}{suffix}");
                assert_eq!(
                    summarize(BufReader::with_capacity(capacity, data.as_bytes())),
                    Ok(ManifestStats { records: 1, unique: 1, logical_bytes: u64::MAX, unique_bytes: u64::MAX })
                );
            }
        }
        let oversized = format!("{digest} 18446744073709551616");
        assert_eq!(summarize(oversized.as_bytes()), Err(ManifestError::InvalidRecord));
    }

    #[test]
    fn reject_noncanonical_digest_and_invalid_separators() {
        let digest = "a".repeat(64);
        for data in [
            format!("{} 1", digest.to_uppercase()),
            format!("{digest}\t1"),
            format!("{digest}  1"),
            format!("{digest} 1\r\n"),
            format!("{digest} 1\n\n"),
            format!("{digest} 1\0"),
        ] {
            assert_eq!(summarize(data.as_bytes()), Err(ManifestError::InvalidRecord));
        }
    }

    #[test]
    fn record_limit() {
        let line = format!("{} 1\n", "a".repeat(64));
        assert_eq!(summarize(line.repeat(MAX_RECORDS + 1).as_bytes()), Err(ManifestError::TooMany));
    }
}
