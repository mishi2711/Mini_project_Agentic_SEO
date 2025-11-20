'use client';
import { useAppState } from '../../store/appState';
import { Prism as SyntaxHighlighter } from 'react-syntax-highlighter';
import { coldarkDark } from 'react-syntax-highlighter/dist/esm/styles/prism';

// This is a READ-ONLY editor. A full read/write editor (like Monaco)
// is a much more complex integration. This simply shows the current state.
export default function EditorPanel() {
  const { currentHTML } = useAppState();

  return (
    <div className="card">
      <h2 className="text-xl font-semibold mb-4">On-Screen HTML Editor (Preview)</h2>
      <div className="bg-gray-900 rounded-md overflow-hidden max-h-[800px] overflow-y-auto">
        <SyntaxHighlighter language="html" style={coldarkDark} customStyle={{ margin: 0 }}>
          {currentHTML}
        </SyntaxHighlighter>
      </div>
    </div>
  );
}