import 'package:firebase_messaging/firebase_messaging.dart';

class NotificationService {
  static final _firebaseMessaging = FirebaseMessaging.instance;

  static Future<void> registerDeviceToken() async {
    String? token = await _firebaseMessaging.getToken();
    // Send token to backend
  }
}
