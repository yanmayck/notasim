import 'package:flutter/material.dart';
import 'core/theme/app_theme.dart';
import 'features/onboarding/onboarding_page.dart';

void main() {
  runApp(const NotaSimApp());
}

class NotaSimApp extends StatelessWidget {
  const NotaSimApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: 'NotaSim',
      debugShowCheckedModeBanner: false,
      theme: AppTheme.theme,
      home: const OnboardingPage(),
    );
  }
}
