//! Narrow experimental C ABI. All parsing remains in the safe Rust crate.
#![deny(unsafe_op_in_unsafe_fn)]
use mm_gift_scan::{scan_batch, MAX_FRAME};
use std::panic::catch_unwind;

/// Returns byte count >= 8 or a negative status. No output written on failure.
/// -1 invalid pointer/length, -2 malformed frame, -3 insufficient output, -4 panic.
/// # Safety
/// Caller must supply readable input and writable output for the given lengths.
/// Buffers must remain valid during this synchronous call; no pointers are retained.
#[no_mangle]
pub unsafe extern "C" fn mm_gift_scan_v1(
    input: *const u8, input_len: usize, output: *mut u8, output_capacity: usize,
) -> i64 {
    if input.is_null() || output.is_null() || input_len > MAX_FRAME || input_len < 8 {
        return -1;
    }
    let outcome = catch_unwind(|| {
        // SAFETY: contract above; length is bounded; borrow ends before writing output.
        let frame = unsafe { std::slice::from_raw_parts(input, input_len) };
        scan_batch(frame)
    });
    let result = match outcome {
        Ok(Ok(value)) => value,
        Ok(Err(_)) => return -2,
        Err(_) => return -4,
    };
    if result.len() > output_capacity { return -3; }
    // SAFETY: caller supplies writable capacity; result owns disjoint allocation.
    unsafe { std::ptr::copy_nonoverlapping(result.as_ptr(), output, result.len()) };
    result.len() as i64
}

#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn contract_rejects_without_output_mutation() {
        let frame = b"MMG1\x01\0\0\0\x02\0\0\0{}";
        let mut out = [0xaa; 16];
        assert_eq!(unsafe { mm_gift_scan_v1(frame.as_ptr(), frame.len(), out.as_mut_ptr(), 15) }, -3);
        assert_eq!(out, [0xaa; 16]);
        assert_eq!(unsafe { mm_gift_scan_v1(std::ptr::null(), 8, out.as_mut_ptr(), 16) }, -1);
        assert_eq!(unsafe { mm_gift_scan_v1(frame.as_ptr(), frame.len(), out.as_mut_ptr(), 16) }, 16);
        assert_eq!(&out[..8], b"MMR1\x01\0\0\0");
    }
}
