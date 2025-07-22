use pyo3::prelude::*;
use std::path::PathBuf;

#[pyclass]
pub struct AudioFileInfo {
    #[pyo3(get)]
    name: PathBuf,
    #[pyo3(get)]
    frames: i32,
    #[pyo3(get)]
    samplerate: i32,
    #[pyo3(get)]
    channels: i32,
    #[pyo3(get)]
    format: String,
    #[pyo3(get)]
    subtype: String,
    #[pyo3(get)]
    endian: String,
    #[pyo3(get)]
    format_info: String,
    #[pyo3(get)]
    subtype_info: String,
    #[pyo3(get)]
    sections: i32,
    #[pyo3(get)]
    extra_info: String,
    #[pyo3(get)]
    duration: f64,
}

#[allow(clippy::too_many_arguments)]
#[pymethods]
impl AudioFileInfo {
    #[new]
    pub fn new(
        name: PathBuf,
        frames: i32,
        samplerate: i32,
        channels: i32,
        format: String,
        subtype: String,
        endian: String,
        format_info: String,
        subtype_info: String,
        sections: i32,
        extra_info: String,
        duration: f64,
    ) -> Self {
        AudioFileInfo {
            name,
            frames,
            samplerate,
            channels,
            format,
            subtype,
            endian,
            format_info,
            subtype_info,
            sections,
            extra_info,
            duration,
        }
    }

    fn __str__(&self) -> String {
        format!(
            "<AudioFileInfo: frames={}, samplerate={}, channels={}, duration={}>",
            self.frames, self.samplerate, self.channels, self.duration
        )
    }

    fn __repr__(&self) -> String {
        format!(
            "AudioFileInfo(frames={}, samplerate={}, channels={}, format='{}', duration={})",
            self.frames, self.samplerate, self.channels, self.format, self.duration
        )
    }
}
