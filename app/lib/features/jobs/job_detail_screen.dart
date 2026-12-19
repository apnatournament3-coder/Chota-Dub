import 'package:flutter/material.dart';

class JobDetailScreen extends StatelessWidget {
  final String jobId;
  const JobDetailScreen({super.key, required this.jobId});

  @override
  Widget build(BuildContext context) {
    final steps = const [
      'VALIDATING','ANALYZING','EXTRACTING_AUDIO','SEPARATING_AUDIO','TRANSCRIBING',
      'DIARIZATION','CHARACTER_ANALYSIS','TRANSLATING','DIALOGUE_ADAPTATION',
      'VOICE_GENERATION','ALIGNMENT','MIXING','QUALITY_CHECK','EXPORTING'
    ];
    return Scaffold(
      appBar: AppBar(title: Text('Job $jobId')),
      body: ListView(
        padding: const EdgeInsets.all(16),
        children: [
          const Text('Real status will load from /api/jobs/{id} when backend+Supabase are configured. No fake progress.'),
          const SizedBox(height: 16),
          for (final s in steps)
            ListTile(
              leading: const Icon(Icons.hourglass_empty),
              title: Text(s),
              subtitle: const Text('PENDING'),
            ),
        ],
      ),
    );
  }
}
