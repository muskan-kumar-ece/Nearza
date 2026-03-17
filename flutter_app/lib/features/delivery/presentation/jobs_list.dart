import 'package:flutter/material.dart';

class DeliveryJobsListPage extends StatelessWidget {
  const DeliveryJobsListPage({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Jobs List')),
      body: const Center(child: Text('Delivery jobs list here')),
    );
  }
}
