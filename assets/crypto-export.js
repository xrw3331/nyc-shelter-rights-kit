export async function sha256Hex(bufferOrString) {
  const bytes = typeof bufferOrString === 'string'
    ? new TextEncoder().encode(bufferOrString)
    : new Uint8Array(bufferOrString);
  const digest = await crypto.subtle.digest('SHA-256', bytes);
  return Array.from(new Uint8Array(digest)).map(b => b.toString(16).padStart(2, '0')).join('');
}

export function downloadBlob(filename, content, mimeType = 'text/plain;charset=utf-8') {
  const blob = new Blob([content], { type: mimeType });
  const url = URL.createObjectURL(blob);
  const a = document.createElement('a');
  a.href = url;
  a.download = filename;
  document.body.appendChild(a);
  a.click();
  a.remove();
  setTimeout(() => URL.revokeObjectURL(url), 1000);
}

export function wipeSessionAndReload() {
  try { sessionStorage.clear(); } catch (_) {}
  window.location.reload();
}
