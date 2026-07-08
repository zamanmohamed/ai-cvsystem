import { useState } from "react";

export default function CVUpload({ file, onFileChange }) {
  const [dragOver, setDragOver] = useState(false);

  function handleChange(event) {
    const selected = event.target.files?.[0] || null;
    onFileChange(selected);
  }

  function handleDrop(event) {
    event.preventDefault();
    setDragOver(false);
    const dropped = event.dataTransfer.files?.[0] || null;
    if (dropped) onFileChange(dropped);
  }

  function handleDragOver(event) {
    event.preventDefault();
    setDragOver(true);
  }

  function handleDragLeave() {
    setDragOver(false);
  }

  const zoneClass = [
    "drop-zone",
    dragOver && "drop-zone-active",
    file && "drop-zone-has-file",
  ]
    .filter(Boolean)
    .join(" ");

  return (
    <div className="field">
      <div className="field-header">
        <span className="step-badge">1</span>
        <label className="field-label" htmlFor="cv-upload">
          Upload your CV
        </label>
      </div>
      <div
        className={zoneClass}
        onDrop={handleDrop}
        onDragOver={handleDragOver}
        onDragLeave={handleDragLeave}
      >
        <input
          id="cv-upload"
          type="file"
          accept=".pdf,.docx"
          onChange={handleChange}
          className="drop-zone-input"
        />
        <div className="drop-zone-icon">{file ? "✓" : "📎"}</div>
        {file ? (
          <>
            <p className="drop-zone-title">{file.name}</p>
            <p className="drop-zone-hint">Click or drop to replace</p>
          </>
        ) : (
          <>
            <p className="drop-zone-title">Drag &amp; drop your CV here</p>
            <p className="drop-zone-hint">or click to browse — PDF or DOCX</p>
          </>
        )}
      </div>
    </div>
  );
}
