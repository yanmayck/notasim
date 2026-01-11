import 'package:flutter/material.dart';
import '../../core/theme/app_theme.dart';
import '../home/home_page.dart';

class RegisterPage extends StatefulWidget {
  final bool isLogin;
  const RegisterPage({super.key, this.isLogin = false});

  @override
  State<RegisterPage> createState() => _RegisterPageState();
}

class _RegisterPageState extends State<RegisterPage> {
  final _formKey = GlobalKey<FormState>();

  // Controllers
  final _nameController = TextEditingController();
  final _emailController = TextEditingController();
  final _docController = TextEditingController(); // CPF/CNPJ
  final _passController = TextEditingController();

  void _submit() async {
    if (_formKey.currentState!.validate()) {
      // Simula API call
      FocusScope.of(context).unfocus();

      ScaffoldMessenger.of(context).showSnackBar(
        SnackBar(
          content: Text(
            widget.isLogin ? 'Entrando...' : 'Criando sua conta segura...',
          ),
          backgroundColor: AppTheme.primaryGreen,
        ),
      );

      await Future.delayed(const Duration(seconds: 2));

      if (mounted) {
        Navigator.of(context).pushAndRemoveUntil(
          MaterialPageRoute(builder: (context) => const HomePage()),
          (route) => false,
        );
      }
    }
  }

  @override
  Widget build(BuildContext context) {
    final isLogin = widget.isLogin;

    return Scaffold(
      backgroundColor: Colors.white,
      appBar: AppBar(
        title: Text(isLogin ? 'Entrar' : 'Criar Conta'),
        elevation: 0,
        backgroundColor: Colors.white,
        foregroundColor: AppTheme.darkSlate,
      ),
      body: SingleChildScrollView(
        padding: const EdgeInsets.all(24),
        child: Form(
          key: _formKey,
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.stretch,
            children: [
              Text(
                isLogin
                    ? 'Bem-vindo de volta!'
                    : 'Comece a economizar\ntempo e dinheiro.',
                style: const TextStyle(
                  fontSize: 28,
                  fontWeight: FontWeight.bold,
                  color: AppTheme.darkSlate,
                  height: 1.2,
                ),
              ),
              const SizedBox(height: 32),

              if (!isLogin) ...[
                TextFormField(
                  controller: _nameController,
                  decoration: const InputDecoration(
                    labelText: 'Nome Completo',
                    prefixIcon: Icon(Icons.person_outline),
                  ),
                  validator: (v) => v!.isEmpty ? 'Nome obrigatório' : null,
                ),
                const SizedBox(height: 16),
                TextFormField(
                  controller: _docController,
                  keyboardType: TextInputType.number,
                  decoration: const InputDecoration(
                    labelText: 'CPF ou CNPJ',
                    prefixIcon: Icon(Icons.badge_outlined),
                  ),
                  validator: (v) => v!.isEmpty ? 'Documento obrigatório' : null,
                ),
                const SizedBox(height: 16),
              ],

              TextFormField(
                controller: _emailController,
                keyboardType: TextInputType.emailAddress,
                decoration: const InputDecoration(
                  labelText: 'E-mail',
                  prefixIcon: Icon(Icons.email_outlined),
                ),
                validator: (v) => !v!.contains('@') ? 'E-mail inválido' : null,
              ),
              const SizedBox(height: 16),

              TextFormField(
                controller: _passController,
                obscureText: true,
                decoration: const InputDecoration(
                  labelText: 'Senha',
                  prefixIcon: Icon(Icons.lock_outline),
                ),
                validator: (v) => v!.length < 6 ? 'Mínimo 6 caracteres' : null,
              ),

              const SizedBox(height: 40),

              ElevatedButton(
                onPressed: _submit,
                style: ElevatedButton.styleFrom(
                  padding: const EdgeInsets.symmetric(vertical: 16),
                ),
                child: Text(isLogin ? 'Acessar App' : 'Criar Conta Grátis'),
              ),
            ],
          ),
        ),
      ),
    );
  }
}
