use mm_scan::{gift_block, scan, ScanError, ABI_VERSION, MAX_BYTES};
use std::io::{self, Read};

fn main() -> std::process::ExitCode {
    let args: Vec<_> = std::env::args_os().skip(1).collect();
    let block = args == [std::ffi::OsString::from("--gift-block-v1")];
    if !block && args != [std::ffi::OsString::from("--scan-v1")] {
        eprintln!("invalid_argument");
        return 2.into();
    }
    let mut data = Vec::new();
    if io::stdin().lock().take((MAX_BYTES + 1) as u64).read_to_end(&mut data).is_err() {
        eprintln!("io_error");
        return 3.into();
    }
    if block {
        return match gift_block(&data) {
            Ok((opening, closing)) => {
                println!("{{\"abi\":{},\"opening\":{},\"closing\":{}}}", ABI_VERSION, opening, closing);
                std::process::ExitCode::SUCCESS
            }
            Err(error) => report_error(error),
        };
    }
    match scan(&data) {
        Ok(value) => {
            println!("{{\"abi\":{},\"bytes\":{},\"newlines\":{}}}",
                     ABI_VERSION, value.bytes, value.newlines);
            std::process::ExitCode::SUCCESS
        }
        Err(error) => report_error(error),
    }
}

fn report_error(error: ScanError) -> std::process::ExitCode {
    let (message, code) = match error {
        ScanError::TooLarge => ("too_large", 4),
        ScanError::InvalidUtf8 => ("invalid_utf8", 5),
        ScanError::UnclosedBlock => ("unclosed_block", 6),
    };
    eprintln!("{message}");
    code.into()
}
