use pyo3::prelude::*;

#[pymodule]
fn sonrw(_m: &Bound<'_, PyModule>) -> PyResult<()> {
    Ok(())
}
