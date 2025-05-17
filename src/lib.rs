use pyo3::prelude::*;
use pyo3_stub_gen::define_stub_info_gatherer;

#[pymodule]
fn sonrw(m: &Bound<'_, PyModule>) -> PyResult<()> {
    Ok(())
}
