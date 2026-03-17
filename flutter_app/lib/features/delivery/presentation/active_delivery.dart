import 'package:flutter/material.dart';

class ActiveDeliveryPage extends StatelessWidget {
  const ActiveDeliveryPage({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Active Delivery')),
      body: const Center(child: Text('Active delivery map + WebSocket here')),
    );
  }
}
