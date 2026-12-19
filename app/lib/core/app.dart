import 'package:flutter/material.dart';

import '../features/dashboard/dashboard_screen.dart';

class ChotaDubApp extends StatelessWidget {
  const ChotaDubApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: 'Chota Dub',
      debugShowCheckedModeBanner: false,
      themeMode: ThemeMode.dark,
      darkTheme: ThemeData(
        brightness: Brightness.dark,
        colorScheme: ColorScheme.fromSeed(
          seedColor: const Color(0xFF7C5CFF),
          brightness: Brightness.dark,
        ),
        useMaterial3: true,
      ),
      home: const DashboardScreen(),
    );
  }
}
