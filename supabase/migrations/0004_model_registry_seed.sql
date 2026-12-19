-- Non-sensitive model registry seed (disabled by default; verify licenses before enabling)
insert into public.model_registry (name, kind, repo_url, version, license, commercial_use, hardware_requirements, enabled, benchmark)
values
('faster-whisper', 'asr', 'https://github.com/SYSTRAN/faster-whisper', 'pending', 'MIT', 'check-model-card', '{"min_ram_gb":4,"gpu":"optional"}', false, '{}'),
('whisperx', 'asr', 'https://github.com/m-bain/whisperX', 'pending', 'BSD-4-Clause', 'check-model-card', '{"min_ram_gb":8,"gpu":"recommended"}', false, '{}'),
('pyannote-audio', 'diarization', 'https://github.com/pyannote/pyannote-audio', 'pending', 'MIT+model-terms', 'check-model-card', '{"min_ram_gb":8,"gpu":"recommended"}', false, '{}'),
('IndicTrans2', 'translation', 'https://github.com/AI4Bharat/IndicTrans2', 'pending', 'MIT', 'check-model-card', '{"min_ram_gb":8,"gpu":"recommended"}', false, '{}'),
('IndicF5', 'tts', 'https://github.com/AI4Bharat/IndicF5', 'pending', 'check-repo', 'check-model-card', '{"min_ram_gb":8,"gpu":"recommended"}', false, '{}'),
('Demucs', 'separation', 'https://github.com/facebookresearch/demucs', 'pending', 'MIT', 'check-model-card', '{"min_ram_gb":8,"gpu":"recommended"}', false, '{}'),
('MuseTalk', 'lipsync', 'https://github.com/TMElyralab/MuseTalk', 'pending', 'check-repo', 'check-model-card', '{"min_ram_gb":16,"gpu":"required"}', false, '{}');
