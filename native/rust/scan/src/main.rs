use mm_scan::{scan, ScanError, ABI_VERSION, MAX_BYTES};
use std::io::{self, Read};

fn main() -> std::process::ExitCode {
    if std::env::args_os().skip(1).collect::<Vec<_>>() != [std::ffi::OsString::from("--scan-v1")] {
        eprintln!("invalid_argument");
        return 2.into();
    }
    let mut data = Vec::new();
    if io::stdin().lock().take((MAX_BYTES + 1) as u64).read_to_end(&mut data).is_err() {
        eprintln!("io_error");
        return 3.into();
    }
    match scan(&data) {
        Ok(value) => {
            println!("{{\"abi\":{},\"bytes\":{},\"newlines\":{}}}",
                     ABI_VERSION, value.bytes, value.newlines);
            std::process::ExitCode::SUCCESS
        }
        Err(ScanError::TooLarge) => { eprintln!("too_large"); 4.into() }
        Err(ScanError::InvalidUtf8) => { eprintln!("invalid_utf8"); 5.into() }
    }
}
