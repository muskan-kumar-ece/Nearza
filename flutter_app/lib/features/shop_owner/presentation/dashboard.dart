import 'package:flutter/material.dart';

class ShopOwnerDashboardPage extends StatelessWidget {
  const ShopOwnerDashboardPage({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Shop Dashboard')),
      body: const Center(child: Text('Shop owner dashboard here')),
    );
  }
}
