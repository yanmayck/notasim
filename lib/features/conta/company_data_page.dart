import 'package:flutter/material.dart';
import '../../core/theme/app_theme.dart';

class CompanyDataPage extends StatefulWidget {
  const CompanyDataPage({super.key});

  @override
  State<CompanyDataPage> createState() => _CompanyDataPageState();
}

class _CompanyDataPageState extends State<CompanyDataPage> {
  final _formKey = GlobalKey<FormState>();
  final _nomeController = TextEditingController(text: "Yan Dev");
  final _docController = TextEditingController(text: "12.345.678/0001-90");
  final _emailController = TextEditingController(text: "yan@dev.com");

  void _save() {
    if (_formKey.currentState!.validate()) {
      ScaffoldMessenger.of(context).showSnackBar(
        const SnackBar(
          content: Text('Dados salvos com sucesso!'),
          backgroundColor: AppTheme.primaryGreen,
        ),
      );
      Navigator.pop(context);
    }
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Dados da Empresa')),
      body: SingleChildScrollView(
        padding: const EdgeInsets.all(24),
        child: Form(
          key: _formKey,
          child: Column(
            children: [
              TextFormField(
                controller: _nomeController,
                decoration: const InputDecoration(
                  labelText: 'Razão Social / Nome',
                ),
              ),
              const SizedBox(height: 16),
              TextFormField(
                controller: _emailController,
                decoration: const InputDecoration(
                  labelText: 'E-mail Comercial',
                ),
              ),
              const SizedBox(height: 16),
              TextFormField(
                controller: _docController,
                decoration: const InputDecoration(labelText: 'CNPJ / CPF'),
              ),
              const SizedBox(height: 32),
              SizedBox(
                width: double.infinity,
                child: ElevatedButton(
                  onPressed: _save,
                  child: const Text('Salvar Alterações'),
                ),
              ),
            ],
          ),
        ),
      ),
    );
  }
}
