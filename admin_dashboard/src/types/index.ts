export interface User {
  id: number;
  email: string;
  phone: string;
  role: string;
  profile_image: string;
}

export interface Shop {
  id: number;
  name: string;
  location: any;
  address: string;
  image_url: string;
  rating: number;
}

export interface Order {
  id: number;
  customer: User;
  shop: Shop;
  status: string;
  total: number;
  created_at: string;
}
