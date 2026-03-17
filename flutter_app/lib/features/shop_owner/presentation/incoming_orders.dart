import 'package:flutter/material.dart';

class IncomingOrdersPage extends StatelessWidget {
  const IncomingOrdersPage({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Incoming Orders')),
      body: const Center(child: Text('Incoming orders here')),
    );
  }
}
