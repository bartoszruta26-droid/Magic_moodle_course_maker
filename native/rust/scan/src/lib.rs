//! Experimental byte-count/UTF-8 kernel. Not a complete GIFT parser.
#![deny(unsafe_code)]

// Only the audited C ABI boundary may construct a slice from a foreign pointer.
#[allow(unsafe_code)]
mod ffi;

pub const ABI_VERSION: u32 = 1;
pub const MAX_BYTES: usize = 16 * 1024 * 1024;

#[derive(Debug, PartialEq, Eq)]
pub enum ScanError {
    TooLarge,
    InvalidUtf8,
    UnclosedBlock,
}

#[derive(Debug, PartialEq, Eq)]
pub struct Scan {
    pub bytes: usize,
    pub newlines: usize,
}

pub fn scan(data: &[u8]) -> Result<Scan, ScanError> {
    if data.len() > MAX_BYTES {
        return Err(ScanError::TooLarge);
    }
    std::str::from_utf8(data).map_err(|_| ScanError::InvalidUtf8)?;
    Ok(Scan {
        bytes: data.len(),
        newlines: data.iter().filter(|&&b| b == b'\n').count(),
    })
}

#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn exact_bytes_and_newlines() {
        let data = "Żółć\r\n\n😀".as_bytes();
        assert_eq!(scan(data), Ok(Scan { bytes: data.len(), newlines: 2 }));
        assert_eq!(scan(b""), Ok(Scan { bytes: 0, newlines: 0 }));
    }
    #[test]
    fn rejects_invalid_and_oversize() {
        for input in [&[0xff][..], &[0xc0, 0x80], &[0xed, 0xa0, 0x80], &[0xe2, 0x82]] {
            assert_eq!(scan(input), Err(ScanError::InvalidUtf8));
        }
        assert_eq!(scan(&vec![0; MAX_BYTES + 1]), Err(ScanError::TooLarge));
    }
    #[test]
    fn exact_limit_and_deterministic_byte_fuzz() {
        let data = vec![b'\n'; MAX_BYTES];
        assert_eq!(scan(&data), Ok(Scan { bytes: MAX_BYTES, newlines: MAX_BYTES }));
        let mut state = 0x1234_5678u32;
        for len in 0..512 {
            let input: Vec<u8> = (0..len).map(|_| {
                state ^= state << 13;
                state ^= state >> 17;
                state ^= state << 5;
                state as u8
            }).collect();
            match std::str::from_utf8(&input) {
                Ok(s) => assert_eq!(scan(&input), Ok(Scan {
                    bytes: input.len(), newlines: s.chars().filter(|&c| c == '\n').count()
                })),
                Err(_) => assert_eq!(scan(&input), Err(ScanError::InvalidUtf8)),
            }
        }
    }
}

/** Locate the first balanced, unescaped answer block in a GIFT fragment.
 * Offsets are UTF-8 byte offsets, not Python code-point offsets.
 * Header detection and question interpretation remain the caller's job.
 */
pub fn gift_block(data: &[u8]) -> Result<(usize, usize), ScanError> {
    if data.len() > MAX_BYTES {
        return Err(ScanError::TooLarge);
    }
    let text = std::str::from_utf8(data).map_err(|_| ScanError::InvalidUtf8)?;
    let mut opening = 0;
    let mut depth = 0usize;
    let mut escaped = false;
    for (offset, ch) in text.char_indices() {
        if escaped {
            escaped = false;
            continue;
        }
        match ch {
            '\\' => escaped = true,
            '{' => {
                if depth == 0 { opening = offset; }
                depth += 1;
            }
            '}' if depth > 0 => {
                depth -= 1;
                if depth == 0 { return Ok((opening, offset)); }
            }
            _ => {}
        }
    }
    Err(ScanError::UnclosedBlock)
}

#[cfg(test)]
mod gift_block_tests {
    use super::*;
    #[test]
    fn escaped_and_nested_braces_with_unicode() {
        let input = "Żółć \\{ tekst {=A {😀} ~B} suffix";
        let (start, end) = gift_block(input.as_bytes()).unwrap();
        assert_eq!(&input[start..=end], "{=A {😀} ~B}");
    }
    #[test]
    fn escaped_backslash_parity_and_byte_offsets() {
        for count in 0..=32 {
            let prefix = format!("Ż😀{}", "\\".repeat(count));
            let input = format!("{prefix}{{A}} {{B}}");
            let (start, end) = gift_block(input.as_bytes()).unwrap();
            let expected = if count % 2 == 0 { "{A}" } else { "{B}" };
            assert_eq!(&input[start..=end], expected);
            assert_eq!(start, if count % 2 == 0 { prefix.len() } else { prefix.len() + 4 });
        }
    }

    #[test]
    fn deeply_nested_and_size_limited_fragments() {
        let input = format!("{}{}", "{".repeat(8192), "}".repeat(8192));
        assert_eq!(gift_block(input.as_bytes()), Ok((0, input.len() - 1)));
        assert_eq!(gift_block(&vec![b'{'; MAX_BYTES + 1]), Err(ScanError::TooLarge));
        assert_eq!(gift_block(b"{A}\xff"), Err(ScanError::InvalidUtf8));
    }

    #[test]
    fn malformed() {
        for input in ["", "abc", "{abc", "{abc\\}", "\\{abc}"] {
            assert_eq!(gift_block(input.as_bytes()), Err(ScanError::UnclosedBlock));
        }
        assert_eq!(gift_block(&[0xff]), Err(ScanError::InvalidUtf8));
    }
}

pub mod manifest;
pub mod archive_names;
