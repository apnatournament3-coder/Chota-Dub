import 'package:dio/dio.dart';
import 'config.dart';

class ApiClient {
  ApiClient({Dio? dio})
      : _dio = dio ??
            Dio(BaseOptions(
              baseUrl: AppConfig.apiBaseUrl,
              connectTimeout: const Duration(seconds: 15),
              receiveTimeout: const Duration(seconds: 30),
              headers: {'Content-Type': 'application/json'},
            ));

  final Dio _dio;

  void setAuthToken(String? token) {
    if (token == null || token.isEmpty) {
      _dio.options.headers.remove('Authorization');
    } else {
      _dio.options.headers['Authorization'] = 'Bearer $token';
    }
  }

  Future<Map<String, dynamic>> health() async {
    final r = await _dio.get('/health');
    return Map<String, dynamic>.from(r.data as Map);
  }

  Future<List<dynamic>> listProjects() async {
    final r = await _dio.get('/projects');
    return (r.data as List).toList();
  }

  Future<Map<String, dynamic>> createProject(Map<String, dynamic> body) async {
    final r = await _dio.post('/projects', data: body);
    return Map<String, dynamic>.from(r.data as Map);
  }
}
