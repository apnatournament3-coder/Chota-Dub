import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';

import 'core/app.dart';

void main() {
  WidgetsFlutterBinding.ensureInitialized();
  // Supabase initialization will be wired when NEW project env is provided at build/runtime.
  runApp(const ProviderScope(child: ChotaDubApp()));
}
