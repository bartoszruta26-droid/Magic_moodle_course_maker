//! Experimental GIFT fragment scanner. No unsafe code or external dependencies.
#![forbid(unsafe_code)]
pub const MAX_FRAME: usize = 8 * 1024 * 1024;
pub const MAX_FRAGMENTS: usize = 100_000;
pub const MISSING: u32 = u32::MAX;

#[derive(Debug, PartialEq, Eq)]
pub enum ScanError {
    FrameLimit,
    InvalidFrame,
    InvalidUtf8,
}

/// Byte offsets of first balanced unescaped brace block; not a full GIFT parser.
pub fn scan_fragment(fragment: &str) -> Option<(u32, u32)> {
    let (mut opening, mut depth, mut escaped) = (0usize, 0usize, false);
    for (pos, ch) in fragment.bytes().enumerate() {
        if escaped {
            escaped = false;
            continue;
        }
        match ch {
            b'\\' => escaped = true,
            b'{' => {
                if depth == 0 { opening = pos; }
                depth += 1;
            }
            b'}' if depth > 0 => {
                depth -= 1;
                if depth == 0 {
                    return Some((u32::try_from(opening).ok()?, u32::try_from(pos).ok()?));
                }
            }
            _ => {}
        }
    }
    None
}

fn read_u32(frame: &[u8], cursor: &mut usize) -> Result<u32, ScanError> {
    let end = cursor.checked_add(4).ok_or(ScanError::InvalidFrame)?;
    let bytes = frame.get(*cursor..end).ok_or(ScanError::InvalidFrame)?;
    *cursor = end;
    Ok(u32::from_le_bytes(bytes.try_into().map_err(|_| ScanError::InvalidFrame)?))
}

/// MMG1 + count:u32LE + repeated(length:u32LE, UTF-8 bytes).
/// MMR1 + count:u32LE + repeated(open:u32LE, close:u32LE); both MAX if missing.
/// Any malformed frame is rejected atomically.
pub fn scan_batch(frame: &[u8]) -> Result<Vec<u8>, ScanError> {
    if frame.len() > MAX_FRAME { return Err(ScanError::FrameLimit); }
    if !frame.starts_with(b"MMG1") { return Err(ScanError::InvalidFrame); }
    let mut cursor = 4;
    let count = read_u32(frame, &mut cursor)? as usize;
    if count > MAX_FRAGMENTS { return Err(ScanError::FrameLimit); }
    let mut out = Vec::with_capacity(8 + 8 * count);
    out.extend_from_slice(b"MMR1");
    out.extend_from_slice(&(count as u32).to_le_bytes());
    for _ in 0..count {
        let length = read_u32(frame, &mut cursor)? as usize;
        let end = cursor.checked_add(length).ok_or(ScanError::InvalidFrame)?;
        let bytes = frame.get(cursor..end).ok_or(ScanError::InvalidFrame)?;
        let text = std::str::from_utf8(bytes).map_err(|_| ScanError::InvalidUtf8)?;
        let (open, close) = scan_fragment(text).unwrap_or((MISSING, MISSING));
        out.extend_from_slice(&open.to_le_bytes());
        out.extend_from_slice(&close.to_le_bytes());
        cursor = end;
    }
    if cursor != frame.len() { return Err(ScanError::InvalidFrame); }
    Ok(out)
}

#[cfg(test)]
mod tests {
    use super::*;
    fn frame(parts: &[&[u8]]) -> Vec<u8> {
        let mut out = b"MMG1".to_vec();
        out.extend_from_slice(&(parts.len() as u32).to_le_bytes());
        for part in parts {
            out.extend_from_slice(&(part.len() as u32).to_le_bytes());
            out.extend_from_slice(part);
        }
        out
    }
    #[test]
    fn unicode_and_escaped_nested_braces() {
        let s = "Żółć \\{ x {a{b}\\}c} tail";
        let a = s.find("{a").unwrap();
        let b = s.find("} tail").unwrap();
        assert_eq!(scan_fragment(s), Some((a as u32, b as u32)));
        assert_eq!(scan_fragment("x {a"), None);
        assert_eq!(scan_fragment("} {}"), Some((2, 3)));
        assert_eq!(scan_fragment("\\ż{}"), Some((3, 4)));
    }
    #[test]
    fn protocol_offsets_and_missing() {
        let out = scan_batch(&frame(&[b"{}", b"{", b""])).unwrap();
        assert_eq!(&out[..8], b"MMR1\x03\x00\x00\x00");
        assert_eq!(&out[8..16], &[0, 0, 0, 0, 1, 0, 0, 0]);
        assert_eq!(&out[16..], &[255; 16]);
    }
    #[test]
    fn invalid_frames_are_rejected() {
        assert_eq!(scan_batch(b"BAD!"), Err(ScanError::InvalidFrame));
        assert_eq!(scan_batch(&frame(&[&[0xff]])), Err(ScanError::InvalidUtf8));
        let mut input = frame(&[b"{}"]);
        input.push(0);
        assert_eq!(scan_batch(&input), Err(ScanError::InvalidFrame));
        input.truncate(10);
        assert_eq!(scan_batch(&input), Err(ScanError::InvalidFrame));
        let mut oversized = b"MMG1".to_vec();
        oversized.extend_from_slice(&((MAX_FRAGMENTS + 1) as u32).to_le_bytes());
        assert_eq!(scan_batch(&oversized), Err(ScanError::FrameLimit));
        assert_eq!(scan_batch(&vec![0; MAX_FRAME + 1]), Err(ScanError::FrameLimit));
    }
}
