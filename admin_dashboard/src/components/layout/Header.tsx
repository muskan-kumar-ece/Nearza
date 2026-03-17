import React from 'react';

const Header: React.FC = () => (
  <header className="bg-gray-900 text-white p-4 flex justify-between items-center">
    <h1 className="text-xl font-bold">Admin Dashboard</h1>
    <div>Profile | Logout</div>
  </header>
);

export default Header;
