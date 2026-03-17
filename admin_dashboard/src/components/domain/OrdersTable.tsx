import React from 'react';
import Table from '../ui/Table';
import { Order } from '../../types';

interface OrdersTableProps {
  orders: Order[];
}

const OrdersTable: React.FC<OrdersTableProps> = ({ orders }) => (
  <Table columns={["id", "customer", "shop", "status", "total", "created_at"]} data={orders} />
);

export default OrdersTable;
