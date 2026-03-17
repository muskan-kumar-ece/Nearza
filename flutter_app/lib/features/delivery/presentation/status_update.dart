import 'package:flutter/material.dart';

class DeliveryStatusUpdatePage extends StatelessWidget {
  const DeliveryStatusUpdatePage({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Status Update')),
      body: const Center(child: Text('Delivery status update here')),
    );
  }
}
