import React from 'react';

interface BadgeProps {
  label: string;
  color?: string;
}

const Badge: React.FC<BadgeProps> = ({ label, color = 'bg-green-500' }) => (
  <span className={`px-2 py-1 rounded text-white ${color}`}>{label}</span>
);

export default Badge;
