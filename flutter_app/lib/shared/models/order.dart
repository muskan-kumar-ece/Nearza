class Order {
  final int id;
  final User customer;
  final Shop shop;
  final String status;
  final double total;
  final String createdAt;

  Order({required this.id, required this.customer, required this.shop, required this.status, required this.total, required this.createdAt});
}
