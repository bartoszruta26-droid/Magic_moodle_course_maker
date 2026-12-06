//! Experimental byte-count/UTF-8 kernel. Not a complete GIFT parser.
#![deny(unsafe_code)]
#[allow(unsafe_code)]
mod ffi;

pub const ABI_VERSION: u32 = 1;
pub const MAX_BYTES: usize = 16 * 1024 * 1024;

#[derive(Debug, PartialEq, Eq)]
pub enum ScanError {
    TooLarge,
    InvalidUtf8,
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
}
