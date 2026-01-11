import 'package:flutter/material.dart';
import '../../core/theme/app_theme.dart';

class EmissionSettingsPage extends StatefulWidget {
  const EmissionSettingsPage({super.key});

  @override
  State<EmissionSettingsPage> createState() => _EmissionSettingsPageState();
}

class _EmissionSettingsPageState extends State<EmissionSettingsPage> {
  // Configs
  bool _autoEmission = false;
  int _selectedDay = 5;
  bool _emitOnPayment = true;
  bool _paymentReminders = true;

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Automação de Emissão')),
      body: ListView(
        padding: const EdgeInsets.all(24),
        children: [
          Container(
            padding: const EdgeInsets.all(16),
            decoration: BoxDecoration(
              color: Colors.blue.shade50,
              borderRadius: BorderRadius.circular(12),
            ),
            child: Row(
              children: [
                const Icon(Icons.auto_awesome, color: Colors.blue),
                const SizedBox(width: 16),
                Expanded(
                  child: Text(
                    'Configure suas regras para não perder prazos e automatizar sua rotina fiscal.',
                    style: TextStyle(color: Colors.blue.shade900),
                  ),
                ),
              ],
            ),
          ),
          const SizedBox(height: 32),

          const Text(
            'Agendamento Recorrente',
            style: TextStyle(fontSize: 18, fontWeight: FontWeight.bold),
          ),
          const SizedBox(height: 12),
          SwitchListTile(
            contentPadding: EdgeInsets.zero,
            value: _autoEmission,
            activeColor: AppTheme.primaryGreen,
            title: const Text('Emitir notas automaticamente'),
            subtitle: const Text('Gera as notas todo mês num dia específico'),
            onChanged: (val) {
              setState(() => _autoEmission = val);
            },
          ),
          if (_autoEmission)
            Padding(
              padding: const EdgeInsets.only(left: 16, top: 8),
              child: Row(
                children: [
                  const Text('Dia do Mês: '),
                  DropdownButton<int>(
                    value: _selectedDay,
                    items: List.generate(30, (index) => index + 1)
                        .map(
                          (day) => DropdownMenuItem(
                            value: day,
                            child: Text(day.toString()),
                          ),
                        )
                        .toList(),
                    onChanged: (val) {
                      if (val != null) setState(() => _selectedDay = val);
                    },
                  ),
                ],
              ),
            ),

          const Divider(height: 48),

          const Text(
            'Gatilhos de Pagamento',
            style: TextStyle(fontSize: 18, fontWeight: FontWeight.bold),
          ),
          const SizedBox(height: 12),
          SwitchListTile(
            contentPadding: EdgeInsets.zero,
            value: _emitOnPayment,
            activeColor: AppTheme.primaryGreen,
            title: const Text('Emitir ao receber pagamento'),
            subtitle: const Text('Requer integração bancária (Open Finance)'),
            onChanged: (val) {
              setState(() => _emitOnPayment = val);
            },
          ),

          const Divider(height: 48),

          const Text(
            'Notificações e Lembretes',
            style: TextStyle(fontSize: 18, fontWeight: FontWeight.bold),
          ),
          const SizedBox(height: 12),
          SwitchListTile(
            contentPadding: EdgeInsets.zero,
            value: _paymentReminders,
            activeColor: AppTheme.primaryGreen,
            title: const Text('Lembretes de Pendências'),
            subtitle: const Text(
              'Avisar quando houver notas não emitidas ou impostos a vencer',
            ),
            onChanged: (val) {
              setState(() => _paymentReminders = val);
            },
          ),

          const SizedBox(height: 40),
          SizedBox(
            width: double.infinity,
            child: ElevatedButton(
              onPressed: () {
                ScaffoldMessenger.of(context).showSnackBar(
                  const SnackBar(
                    content: Text('Configurações salvas!'),
                    backgroundColor: AppTheme.primaryGreen,
                  ),
                );
                Navigator.pop(context);
              },
              child: const Text('Salvar Configurações'),
            ),
          ),
        ],
      ),
    );
  }
}
