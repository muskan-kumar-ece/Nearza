import React from 'react';
import Table from '../ui/Table';
import { Shop } from '../../types';

interface ShopsTableProps {
  shops: Shop[];
}

const ShopsTable: React.FC<ShopsTableProps> = ({ shops }) => (
  <Table columns={["id", "name", "address", "rating"]} data={shops} />
);

export default ShopsTable;
