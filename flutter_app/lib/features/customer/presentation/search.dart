import 'package:flutter/material.dart';

class CustomerSearchPage extends StatelessWidget {
  const CustomerSearchPage({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Search Products')),
      body: const Center(child: Text('Cross-shop search here')),
    );
  }
}
