import 'package:flutter/material.dart';
import '../../core/theme/app_theme.dart';

class IssueInvoicePage extends StatefulWidget {
  const IssueInvoicePage({super.key});

  @override
  State<IssueInvoicePage> createState() => _IssueInvoicePageState();
}

class _IssueInvoicePageState extends State<IssueInvoicePage> {
  final _formKey = GlobalKey<FormState>();
  final _valorController = TextEditingController();
  final _cpfTomadorController = TextEditingController();
  final _descricaoController = TextEditingController();

  // Simulação de Dados vindos do Backend (Perfil do Usuário)
  // Em produção, isso viria de um Provider ou Controller acessando a API
  // GET /users/me -> { "regime": "NANO" }
  final bool _isNano = true; // Definido pelo cadastro, não editável aqui

  // Cálculos
  double _valorBruto = 0.0;
  double _ibs = 0.0;
  double _cbs = 0.0;
  double _liquido = 0.0;

  // Alíquotas de Teste 2026 (Estimativa para demonstração: 26.5%)
  static const double _aliquotaEstimada = 0.265;

  void _calcularImpostos() {
    final valorTexto = _valorController.text.replaceAll(',', '.');
    final bruto = double.tryParse(valorTexto) ?? 0.0;

    setState(() {
      _valorBruto = bruto;

      if (_isNano) {
        _ibs = 0;
        _cbs = 0;
        _liquido = bruto;
      } else {
        // Cálculo simplificado do Split Payment para visualização
        final impostoTotal = bruto * _aliquotaEstimada;
        _ibs = impostoTotal * (15 / 26.5);
        _cbs = impostoTotal * (11.5 / 26.5);
        _liquido = bruto - impostoTotal;
      }
    });
  }

  void _emitirNota() async {
    if (_formKey.currentState!.validate()) {
      ScaffoldMessenger.of(context).showSnackBar(
        const SnackBar(
          content: Text('Enviando para API Nacional...'),
          backgroundColor: AppTheme.primaryGreen,
        ),
      );

      await Future.delayed(const Duration(seconds: 2));

      if (mounted) {
        showDialog(
          context: context,
          builder: (context) => AlertDialog(
            icon: const Icon(
              Icons.check_circle,
              color: AppTheme.primaryGreen,
              size: 48,
            ),
            title: const Text('Nota Emitida!'),
            content: Text(
              'Sucesso!\n\nRegime: ${_isNano ? "Nanoempreendedor (Isento)" : "Tributado"}\n\nO valor de R\$ ${_liquido.toStringAsFixed(2)} será liberado após o Split Payment.',
              textAlign: TextAlign.center,
            ),
            actions: [
              TextButton(
                onPressed: () => Navigator.pop(context),
                child: const Text('OK'),
              ),
            ],
          ),
        );
      }
    }
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Emitir NFS-e')),
      body: SingleChildScrollView(
        padding: const EdgeInsets.all(20),
        child: Form(
          key: _formKey,
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.stretch,
            children: [
              // Card Informativo do Regime
              Container(
                padding: const EdgeInsets.all(12),
                decoration: BoxDecoration(
                  color: _isNano
                      ? AppTheme.lightGreen.withOpacity(0.5)
                      : Colors.amber.withOpacity(0.2),
                  borderRadius: BorderRadius.circular(12),
                  border: Border.all(
                    color: _isNano ? AppTheme.primaryGreen : Colors.amber,
                    width: 1,
                  ),
                ),
                child: Row(
                  children: [
                    Icon(
                      _isNano ? Icons.verified : Icons.info_outline,
                      color: _isNano
                          ? AppTheme.primaryGreen
                          : Colors.amber.shade800,
                    ),
                    const SizedBox(width: 12),
                    Expanded(
                      child: Column(
                        crossAxisAlignment: CrossAxisAlignment.start,
                        children: [
                          Text(
                            _isNano
                                ? 'Regime Nanoempreendedor'
                                : 'Regime Normal',
                            style: TextStyle(
                              fontWeight: FontWeight.bold,
                              color: _isNano
                                  ? AppTheme.primaryGreen
                                  : Colors.amber.shade900,
                            ),
                          ),
                          Text(
                            _isNano
                                ? 'Isenção automática de IBS e CBS aplicada.'
                                : 'Sujeito ao Split Payment (IBS/CBS).',
                            style: TextStyle(
                              fontSize: 12,
                              color: _isNano
                                  ? AppTheme.darkSlate
                                  : Colors.black87,
                            ),
                          ),
                        ],
                      ),
                    ),
                  ],
                ),
              ),

              const SizedBox(height: 24),

              const Text(
                'Dados do Serviço',
                style: TextStyle(fontSize: 18, fontWeight: FontWeight.bold),
              ),
              const SizedBox(height: 16),

              // Valor do Serviço
              TextFormField(
                controller: _valorController,
                keyboardType: const TextInputType.numberWithOptions(
                  decimal: true,
                ),
                style: const TextStyle(
                  fontSize: 20,
                  fontWeight: FontWeight.bold,
                ),
                decoration: const InputDecoration(
                  labelText: 'Valor Total da Nota (R\$)',
                  prefixText: 'R\$ ',
                ),
                onChanged: (_) => _calcularImpostos(),
                validator: (v) => v!.isEmpty ? 'Digite o valor' : null,
              ),

              const SizedBox(height: 16),

              // Tomador
              TextFormField(
                controller: _cpfTomadorController,
                keyboardType: TextInputType.number,
                decoration: const InputDecoration(
                  labelText: 'CPF/CNPJ do Cliente',
                  prefixIcon: Icon(Icons.person_outline),
                ),
                validator: (v) => v!.isEmpty ? 'Obrigatório' : null,
              ),

              const SizedBox(height: 16),

              // Descrição
              TextFormField(
                controller: _descricaoController,
                maxLines: 2,
                decoration: const InputDecoration(
                  labelText: 'Descrição do Serviço',
                  alignLabelWithHint: true,
                ),
                validator: (v) => v!.isEmpty ? 'Descreva o serviço' : null,
              ),

              const SizedBox(height: 32),

              // Split Payment Visualizer
              Container(
                padding: const EdgeInsets.all(20),
                decoration: BoxDecoration(
                  color: Colors.white,
                  borderRadius: BorderRadius.circular(20),
                  border: Border.all(color: Colors.grey.shade200),
                  boxShadow: [
                    BoxShadow(
                      color: Colors.black.withOpacity(0.05),
                      blurRadius: 10,
                      offset: const Offset(0, 4),
                    ),
                  ],
                ),
                child: Column(
                  children: [
                    const Text(
                      'PREVISÃO DO PAGAMENTO (SPLIT)',
                      style: TextStyle(
                        fontSize: 12,
                        fontWeight: FontWeight.bold,
                        color: Colors.grey,
                        letterSpacing: 1.1,
                      ),
                    ),
                    const Divider(height: 24),
                    _SplitRow(
                      label: 'Cliente Paga',
                      value: _valorBruto,
                      isBold: true,
                    ),
                    const SizedBox(height: 8),
                    if (!_isNano)
                      _SplitRow(
                        label: 'IBS + CBS (Retido)',
                        value: -(_ibs + _cbs),
                        color: Colors.red.shade400,
                        icon: Icons.safety_divider,
                      )
                    else
                      Padding(
                        padding: const EdgeInsets.symmetric(vertical: 4.0),
                        child: Row(
                          mainAxisAlignment: MainAxisAlignment.spaceBetween,
                          children: [
                            const Row(
                              children: [
                                Icon(
                                  Icons.check,
                                  size: 16,
                                  color: AppTheme.primaryGreen,
                                ),
                                SizedBox(width: 8),
                                Text(
                                  'Impostos (Nano)',
                                  style: TextStyle(
                                    color: AppTheme.primaryGreen,
                                  ),
                                ),
                              ],
                            ),
                            const Text(
                              'R\$ 0.00',
                              style: TextStyle(
                                fontWeight: FontWeight.bold,
                                color: AppTheme.primaryGreen,
                              ),
                            ),
                          ],
                        ),
                      ),

                    const Divider(height: 24),
                    _SplitRow(
                      label: 'VOCÊ RECEBE',
                      value: _liquido,
                      isBold: true,
                      color: AppTheme.primaryGreen,
                      fontSize: 20,
                    ),
                  ],
                ),
              ),

              const SizedBox(height: 32),

              ElevatedButton.icon(
                onPressed: _emitirNota,
                icon: const Icon(Icons.send),
                label: const Text('Emitir Nota Fiscal'),
              ),
            ],
          ),
        ),
      ),
    );
  }
}

class _SplitRow extends StatelessWidget {
  final String label;
  final double value;
  final bool isBold;
  final Color? color;
  final double fontSize;
  final IconData? icon;

  const _SplitRow({
    required this.label,
    required this.value,
    this.isBold = false,
    this.color,
    this.fontSize = 16,
    this.icon,
  });

  @override
  Widget build(BuildContext context) {
    return Row(
      mainAxisAlignment: MainAxisAlignment.spaceBetween,
      children: [
        Row(
          children: [
            if (icon != null) ...[
              Icon(icon, size: 16, color: color),
              const SizedBox(width: 8),
            ],
            Text(
              label,
              style: TextStyle(
                fontWeight: isBold ? FontWeight.bold : FontWeight.normal,
                fontSize: fontSize,
                color: color ?? AppTheme.darkSlate,
              ),
            ),
          ],
        ),
        Text(
          'R\$ ${value.abs().toStringAsFixed(2)}',
          style: TextStyle(
            fontWeight: isBold ? FontWeight.bold : FontWeight.normal,
            fontSize: fontSize,
            color: color ?? AppTheme.darkSlate,
          ),
        ),
      ],
    );
  }
}
