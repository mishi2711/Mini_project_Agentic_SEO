// This utility function lives on the frontend.
// It triggers a file download in the user's browser.

export const downloadFile = (filename, content, mimeType) => {
  // Create a blob (a file-like object)
  const blob = new Blob([content], { type: mimeType });

  // Create an invisible 'a' element to trigger the download
  const element = document.createElement('a');
  
  // Create a URL for the blob
  element.href = URL.createObjectURL(blob);
  
  // Set the file name
  element.download = filename;
  
  // Append to the DOM, click it, and then remove it
  document.body.appendChild(element);
  element.click();
  document.body.removeChild(element);
  
  // Revoke the URL to free up memory
  URL.revokeObjectURL(element.href);
};