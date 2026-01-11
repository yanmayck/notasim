import 'package:flutter/material.dart';

class AppTheme {
  // Cores Premium
  static const Color primaryGreen = Color(0xFF065F46); // Emerald 800
  static const Color secondary = Color(0xFF10B981); // Emerald 500
  static const Color lightGreen = Color(0xFFD1FAE5); // Emerald 100
  static const Color darkSlate = Color(0xFF1F2937); // Gray 800
  static const Color background = Color(0xFFF9FAFB); // Gray 50

  static final ThemeData theme = ThemeData(
    useMaterial3: true,
    scaffoldBackgroundColor: background,
    colorScheme: ColorScheme.fromSeed(
      seedColor: primaryGreen,
      primary: primaryGreen,
      secondary: const Color(0xFF10B981), // Emerald 500
      surface: Colors.white,
      background: background,
    ),
    appBarTheme: const AppBarTheme(
      backgroundColor: Colors.transparent, // Moderno: transparente/flat
      foregroundColor: darkSlate,
      centerTitle: false,
      elevation: 0,
      titleTextStyle: TextStyle(
        color: darkSlate,
        fontSize: 22,
        fontWeight: FontWeight.w800, // Extra bold
        letterSpacing: -0.5,
      ),
    ),
    elevatedButtonTheme: ElevatedButtonThemeData(
      style: ElevatedButton.styleFrom(
        backgroundColor: primaryGreen,
        foregroundColor: Colors.white,
        elevation: 0,
        padding: const EdgeInsets.symmetric(horizontal: 24, vertical: 16),
        shape: RoundedRectangleBorder(
          borderRadius: BorderRadius.circular(16), // Bordas mais arredondadas
        ),
        textStyle: const TextStyle(fontSize: 16, fontWeight: FontWeight.bold),
      ),
    ),
    cardTheme: CardThemeData(
      elevation: 0, // Flat design
      shape: RoundedRectangleBorder(
        borderRadius: BorderRadius.circular(20),
        side: BorderSide(color: Colors.grey.shade200), // Borda sutil
      ),
      color: Colors.white,
      margin: EdgeInsets.zero,
    ),
    inputDecorationTheme: InputDecorationTheme(
      border: OutlineInputBorder(
        borderRadius: BorderRadius.circular(16),
        borderSide: BorderSide(color: Colors.grey.shade300),
      ),
      enabledBorder: OutlineInputBorder(
        borderRadius: BorderRadius.circular(16),
        borderSide: BorderSide(color: Colors.grey.shade300),
      ),
      focusedBorder: OutlineInputBorder(
        borderRadius: BorderRadius.circular(16),
        borderSide: const BorderSide(color: primaryGreen, width: 2),
      ),
      filled: true,
      fillColor: Colors.white,
      contentPadding: const EdgeInsets.symmetric(horizontal: 20, vertical: 18),
      labelStyle: TextStyle(color: Colors.grey.shade600),
    ),
  );
}
