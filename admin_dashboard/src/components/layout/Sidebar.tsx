import React from 'react';
import Link from 'next/link';

const Sidebar: React.FC = () => (
  <aside className="w-64 bg-gray-800 text-white h-screen p-4">
    <nav>
      <ul>
        <li><Link href="/shops">Shops</Link></li>
        <li><Link href="/users">Users</Link></li>
        <li><Link href="/orders">Orders</Link></li>
        <li><Link href="/delivery">Delivery</Link></li>
        <li><Link href="/analytics">Analytics</Link></li>
        <li><Link href="/settings">Settings</Link></li>
      </ul>
    </nav>
  </aside>
);

export default Sidebar;
