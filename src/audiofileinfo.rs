use pyo3::prelude::*;
<<<<<<< HEAD
use pyo3_stub_gen::derive::gen_stub_pyclass;
use pyo3_stub_gen::derive::gen_stub_pymethods;
use std::path::PathBuf;

#[gen_stub_pyclass]
#[pyclass]
pub struct AudioFileInfo {
    #[pyo3(get, set)]
    name: PathBuf,
    #[pyo3(get)]
    frames: Option<i32>,
    #[pyo3(get)]
    samplerate: Option<i32>,
    #[pyo3(get)]
    channels: Option<i32>,
    #[pyo3(get)]
    format: Option<String>,
    #[pyo3(get)]
    subtype: Option<String>,
    #[pyo3(get)]
    endian: Option<String>,
    #[pyo3(get)]
    format_info: Option<String>,
    #[pyo3(get)]
    subtype_info: Option<String>,
    #[pyo3(get)]
    sections: Option<i32>,
    #[pyo3(get)]
    extra_info: Option<String>,
    #[pyo3(get)]
    duration: Option<f64>,
}

#[gen_stub_pymethods]
#[pymethods]
impl AudioFileInfo {
    #[new]
    pub fn new(name: PathBuf) -> Self {
        AudioFileInfo {
            name,
            frames: None,
            samplerate: None,
            channels: None,
            format: None,
            subtype: None,
            endian: None,
            format_info: None,
            subtype_info: None,
            sections: None,
            extra_info: None,
            duration: None,
        }
    }

    fn __str__(&self) -> String {
        format!(
            "<AudioFileInfo: frames={:#?}, samplerate={:#?}, channels={:#?}, duration={:#?}>",
            self.frames, self.samplerate, self.channels, self.duration
        )
    }

    fn __repr__(&self) -> String {
        format!(
            "AudioFileInfo(frames={:#?}, samplerate={:#?}, channels={:#?}, format='{:#?}', duration={:#?})",
            self.frames, self.samplerate, self.channels, self.format, self.duration
        )
    }
}
