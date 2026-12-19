import 'package:flutter/material.dart';

class DashboardScreen extends StatelessWidget {
  const DashboardScreen({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Chota Dub Studio')),
      body: Padding(
        padding: const EdgeInsets.all(24),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Text('Phase 1 foundation', style: Theme.of(context).textTheme.headlineSmall),
            const SizedBox(height: 12),
            const Text(
              'Project setup in progress. This build is a real foundation shell (no fake AI processing). '
              'Next: connect NEW Supabase auth + project list + upload flow.',
            ),
            const SizedBox(height: 24),
            Wrap(
              spacing: 12,
              runSpacing: 12,
              children: const [
                _StatusCard(title: 'Backend', status: 'Skeleton ready (/api/health)'),
                _StatusCard(title: 'Supabase', status: 'NEW project not configured'),
                _StatusCard(title: 'Cloudflare R2', status: 'NEW bucket not configured'),
                _StatusCard(title: 'AI Worker', status: 'Not connected (no fake processing)'),
              ],
            ),
          ],
        ),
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
      width: 280,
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
