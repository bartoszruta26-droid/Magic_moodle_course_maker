#![forbid(unsafe_code)]
use std::io::{self, Read, Write};
use mm_gift_scan::{scan_batch, MAX_FRAME};

fn run() -> Result<(), String> {
    let mut input = Vec::new();
    io::stdin().lock().take((MAX_FRAME + 1) as u64).read_to_end(&mut input)
        .map_err(|e| e.to_string())?;
    let output = scan_batch(&input).map_err(|e| format!("{e:?}"))?;
    io::stdout().lock().write_all(&output).map_err(|e| e.to_string())
}
fn main() {
    if let Err(error) = run() {
        eprintln!("mm-gift-scan: {error}");
        std::process::exit(2);
    }
}
