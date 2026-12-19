import 'package:flutter/material.dart';

import '../projects/projects_screen.dart';
import '../auth/login_screen.dart';
import '../../core/config.dart';

class DashboardScreen extends StatelessWidget {
  const DashboardScreen({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('Chota Dub Studio'),
        actions: [
          TextButton.icon(
            onPressed: () => Navigator.of(context).push(
              MaterialPageRoute(builder: (_) => const LoginScreen()),
            ),
            icon: const Icon(Icons.person),
            label: const Text('Sign in'),
          ),
          TextButton.icon(
            onPressed: () => Navigator.of(context).push(
              MaterialPageRoute(builder: (_) => const ProjectsScreen()),
            ),
            icon: const Icon(Icons.folder_open),
            label: const Text('Projects'),
          ),
          const SizedBox(width: 8),
        ],
      ),
      body: ListView(
        padding: const EdgeInsets.all(24),
        children: [
          Text('Phase 1 foundation', style: Theme.of(context).textTheme.headlineSmall),
          const SizedBox(height: 12),
          const Text(
            'Real foundation shell (no fake AI processing). Next: connect NEW Supabase auth + project list + upload flow + worker.',
          ),
          const SizedBox(height: 16),
          Text('API: ${AppConfig.apiBaseUrl}', style: Theme.of(context).textTheme.bodySmall),
          const SizedBox(height: 24),
          Wrap(
            spacing: 12,
            runSpacing: 12,
            children: [
              _StatusCard(title: 'Backend', status: 'FastAPI skeleton ready (/api/health, projects/jobs/media endpoints)'),
              _StatusCard(title: 'FFprobe', status: 'Installed; validation step tested on sample video'),
              _StatusCard(title: 'Supabase', status: AppConfig.supabaseConfigured ? 'Configured (build-time)' : 'NEW project not configured'),
              _StatusCard(title: 'Cloudflare R2', status: 'NEW bucket not configured (signed upload API ready)'),
              _StatusCard(title: 'AI Worker', status: 'Pipeline state machine skeleton only; no fake processing'),
            ],
          ),
        ],
      ),
    );
  }
}

class _StatusCard extends StatelessWidget {
  final String title;
  final String status;
  const _StatusCard({required this.title, required this.status});

  @override
  Widget build(BuildContext context) {
    return SizedBox(
      width: 300,
      child: Card(
        child: Padding(
          padding: const EdgeInsets.all(16),
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              Text(title, style: Theme.of(context).textTheme.titleMedium),
              const SizedBox(height: 8),
              Text(status),
            ],
          ),
        ),
      ),
    );
  }
}
