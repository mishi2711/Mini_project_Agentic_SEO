'use client';
import { useState } from 'react';
import { useAppState } from '../../store/appState';
import { seoApi } from '../../api/seoApi';
import { downloadFile } from '../../utils/htmlParser';

export default function ExportPanel() {
  const { currentHTML, diffLog } = useAppState();
  const [isExporting, setIsExporting] = useState(false);

  const handleExport = async () => {
    setIsExporting(true);
    try {
      const response = await seoApi.getExportData(currentHTML, diffLog);
      const { files } = response.data;
      
      // Trigger HTML download
      downloadFile(
        files.html.filename,
        files.html.content,
        'text/html'
      );
      
      // Trigger JSON download
      downloadFile(
        files.json.filename,
        JSON.stringify(files.json.content, null, 2),
        'application/json'
      );
      
    } catch (error) {
      console.error("Export failed:", error);
      alert("Export failed.");
    } finally {
      setIsExporting(false);
    }
  };

  return (
    <div className="card">
      <h2 className="text-xl font-semibold mb-4">Export Results</h2>
      <button
        onClick={handleExport}
        disabled={isExporting}
        className="btn btn-primary w-full"
      >
        {isExporting ? 'Exporting...' : 'Download HTML + JSON Log'}
      </button>
    </div>
  );
}