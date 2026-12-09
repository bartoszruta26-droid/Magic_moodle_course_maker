//! Experimental C ABI. No allocation or ownership crosses the boundary.
use crate::{scan, ScanError, ABI_VERSION, MAX_BYTES};

#[no_mangle]
pub extern "C" fn mm_scan_abi_version() -> u32 {
    ABI_VERSION
}

/// Return LF count on success, -4 for excessive input, -5 for invalid UTF-8,
/// or -7 for a null pointer with nonzero length.
///
/// # Safety
/// For nonzero length within MAX_BYTES, data must point to a readable,
/// immutable region of at least len bytes for the duration of this call.
#[no_mangle]
pub unsafe extern "C" fn mm_scan_v1(data: *const u8, len: usize) -> i64 {
    if len > MAX_BYTES {
        return -4;
    }
    let bytes = if len == 0 {
        &[]
    } else {
        if data.is_null() {
            return -7;
        }
        // SAFETY: caller provides the readable buffer under the ABI contract.
        unsafe { std::slice::from_raw_parts(data, len) }
    };
    match scan(bytes) {
        Ok(value) => value.newlines as i64,
        Err(ScanError::TooLarge) => -4,
        Err(ScanError::InvalidUtf8) => -5,
        Err(ScanError::UnclosedBlock) => -7,
    }
}

#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn abi_and_boundary() {
        assert_eq!(mm_scan_abi_version(), 1);
        unsafe {
            assert_eq!(mm_scan_v1(std::ptr::null(), 0), 0);
            assert_eq!(mm_scan_v1(std::ptr::null(), 1), -7);
            assert_eq!(mm_scan_v1(std::ptr::null(), MAX_BYTES + 1), -4);
            let input = b"a\0\nb";
            assert_eq!(mm_scan_v1(input.as_ptr(), input.len()), 1);
            assert_eq!(mm_scan_v1([0xffu8].as_ptr(), 1), -5);
        }
    }
}
