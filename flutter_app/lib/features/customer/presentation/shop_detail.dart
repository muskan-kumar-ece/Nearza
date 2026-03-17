import 'package:flutter/material.dart';

class ShopDetailPage extends StatelessWidget {
  const ShopDetailPage({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Shop Detail')),
      body: const Center(child: Text('Shop details here')),
    );
  }
}
