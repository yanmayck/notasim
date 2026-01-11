import 'package:flutter/material.dart';
import '../../core/theme/app_theme.dart';
import 'invoice_detail_page.dart';

class HistoryPage extends StatelessWidget {
  const HistoryPage({super.key});

  @override
  Widget build(BuildContext context) {
    // Mock Data
    final List<Map<String, dynamic>> history = [
      {
        'date': '27/12/2026',
        'tomador': 'Tech Solutions Ltda',
        'valor': 1000.00,
        'status': 'Autorizada',
        'color': Colors.green,
      },
      {
        'date': '20/12/2026',
        'tomador': 'Agência Criativa',
        'valor': 2500.00,
        'status': 'Autorizada',
        'color': Colors.green,
      },
      {
        'date': '15/12/2026',
        'tomador': 'Cliente Exemplo SA',
        'valor': 150.00,
        'status': 'Cancelada',
        'color': Colors.red,
      },
      {
        'date': '10/12/2026',
        'tomador': 'Consultoria XP',
        'valor': 5000.00,
        'status': 'Em Processamento',
        'color': Colors.orange,
      },
    ];

    return Scaffold(
      appBar: AppBar(title: const Text('Histórico de Notas')),
      body: ListView.builder(
        padding: const EdgeInsets.all(20),
        itemCount: history.length,
        itemBuilder: (context, index) {
          final item = history[index];
          return Card(
            margin: const EdgeInsets.only(bottom: 16),
            clipBehavior: Clip.antiAlias,
            child: InkWell(
              onTap: () {
                Navigator.push(
                  context,
                  MaterialPageRoute(
                    builder: (context) => InvoiceDetailPage(invoice: item),
                  ),
                );
              },
              child: Padding(
                padding: const EdgeInsets.all(16.0),
                child: Row(
                  children: [
                    Container(
                      width: 4,
                      height: 40,
                      decoration: BoxDecoration(
                        color: item['color'],
                        borderRadius: BorderRadius.circular(2),
                      ),
                    ),
                    const SizedBox(width: 16),
                    Expanded(
                      child: Column(
                        crossAxisAlignment: CrossAxisAlignment.start,
                        children: [
                          Text(
                            item['tomador'],
                            style: const TextStyle(
                              fontWeight: FontWeight.bold,
                              fontSize: 16,
                            ),
                          ),
                          Text(
                            'Emitida em: ${item['date']}',
                            style: TextStyle(
                              color: Colors.grey.shade600,
                              fontSize: 14,
                            ),
                          ),
                        ],
                      ),
                    ),
                    Column(
                      crossAxisAlignment: CrossAxisAlignment.end,
                      children: [
                        Text(
                          'R\$ ${item['valor'].toStringAsFixed(2)}',
                          style: const TextStyle(
                            fontWeight: FontWeight.bold,
                            fontSize: 16,
                          ),
                        ),
                        Text(
                          item['status'],
                          style: TextStyle(
                            color: item['color'],
                            fontWeight: FontWeight.bold,
                            fontSize: 12,
                          ),
                        ),
                      ],
                    ),
                  ],
                ),
              ),
            ),
          );
        },
      ),
    );
  }
}
