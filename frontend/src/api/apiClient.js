const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || "http://localhost:8000";

async function handleResponse(response) {
  if (!response.ok) {
    let detail = "Request failed.";
    try {
      const data = await response.json();
      detail = data.detail || detail;
    } catch {
      detail = `Request failed with status ${response.status}.`;
    }
    throw new Error(detail);
  }
  return response.json();
}

export async function analyseCvJob(cvFile, jobDescription) {
  const formData = new FormData();
  formData.append("cv_file", cvFile);
  formData.append("job_description", jobDescription);

  const response = await fetch(`${API_BASE_URL}/api/analyse`, {
    method: "POST",
    body: formData,
  });

  return handleResponse(response);
}

export async function generateCoverLetter(cvFile, jobDescription) {
  const formData = new FormData();
  formData.append("cv_file", cvFile);
  formData.append("job_description", jobDescription);

  const response = await fetch(`${API_BASE_URL}/api/generate-cover-letter`, {
    method: "POST",
    body: formData,
  });

  return handleResponse(response);
}

export async function getHistory() {
  const response = await fetch(`${API_BASE_URL}/api/history`);
  return handleResponse(response);
}

export async function getHistoryRecord(id) {
  const response = await fetch(`${API_BASE_URL}/api/history/${id}`);
  return handleResponse(response);
}
