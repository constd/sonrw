use pyo3::prelude::*;

mod audiofileinfo;

#[pymodule]
fn sonrw(m: &Bound<'_, PyModule>) -> PyResult<()> {
    m.add_class::<audiofileinfo::AudioFileInfo>()?;
    Ok(())
}
