import 'package:flutter/material.dart';

class ProjectsScreen extends StatelessWidget {
  const ProjectsScreen({super.key});

  @override
  Widget build(BuildContext context) {
    // Phase 1: real API wiring comes after NEW Supabase/R2 config is provided.
    return Scaffold(
      appBar: AppBar(title: const Text('Projects')),
      body: const Center(
        child: Padding(
          padding: EdgeInsets.all(24),
          child: Text(
            'No projects loaded yet.\n\nNext wiring: Supabase Auth + GET/POST /api/projects + upload flow.\n(No fake data shown.)',
            textAlign: TextAlign.center,
          ),
        ),
      ),
      floatingActionButton: FloatingActionButton.extended(
        onPressed: () {
          ScaffoldMessenger.of(context).showSnackBar(
            const SnackBar(content: Text('New Project form will be connected to /api/projects (Phase 1).')),
          );
        },
        icon: const Icon(Icons.add),
        label: const Text('New Project'),
      ),
    );
  }
}
