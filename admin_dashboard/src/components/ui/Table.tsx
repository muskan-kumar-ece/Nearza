import React from 'react';

interface TableProps {
  columns: string[];
  data: any[];
}

const Table: React.FC<TableProps> = ({ columns, data }) => (
  <table className="min-w-full border">
    <thead>
      <tr>
        {columns.map((col) => (
          <th key={col} className="px-4 py-2 border-b">{col}</th>
        ))}
      </tr>
    </thead>
    <tbody>
      {data.map((row, idx) => (
        <tr key={idx}>
          {columns.map((col) => (
            <td key={col} className="px-4 py-2 border-b">{row[col]}</td>
          ))}
        </tr>
      ))}
    </tbody>
  </table>
);

export default Table;
