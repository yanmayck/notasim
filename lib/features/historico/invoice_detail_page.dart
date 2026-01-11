import 'package:flutter/material.dart';
import '../../core/theme/app_theme.dart';
import 'package:share_plus/share_plus.dart';

class InvoiceDetailPage extends StatelessWidget {
  final Map<String, dynamic> invoice;

  const InvoiceDetailPage({super.key, required this.invoice});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Detalhes da Nota')),
      body: SingleChildScrollView(
        padding: const EdgeInsets.all(24),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.stretch,
          children: [
            // Status Banner
            Container(
              padding: const EdgeInsets.symmetric(vertical: 16, horizontal: 24),
              decoration: BoxDecoration(
                color: (invoice['color'] as Color).withOpacity(0.1),
                borderRadius: BorderRadius.circular(12),
                border: Border.all(color: invoice['color']),
              ),
              child: Row(
                children: [
                  Icon(
                    invoice['status'] == 'Autorizada'
                        ? Icons.check_circle
                        : Icons.info,
                    color: invoice['color'],
                    size: 30,
                  ),
                  const SizedBox(width: 16),
                  Column(
                    crossAxisAlignment: CrossAxisAlignment.start,
                    children: [
                      Text(
                        'Status Atual',
                        style: TextStyle(
                          color: Colors.grey.shade600,
                          fontSize: 12,
                        ),
                      ),
                      Text(
                        invoice['status'],
                        style: TextStyle(
                          color: invoice['color'],
                          fontWeight: FontWeight.bold,
                          fontSize: 18,
                        ),
                      ),
                    ],
                  ),
                ],
              ),
            ),

            const SizedBox(height: 32),

            _InfoRow(label: 'Tomador do Serviço', value: invoice['tomador']),
            const Divider(),
            _InfoRow(label: 'Data de Emissão', value: invoice['date']),
            const Divider(),
            _InfoRow(
              label: 'Valor Total',
              value: 'R\$ ${invoice['valor'].toStringAsFixed(2)}',
            ),
            const Divider(),
            const _InfoRow(
              label: 'Descrição',
              value:
                  'Desenvolvimento de Software - Manutenção Mensal e Suporte Técnico Especializado.',
            ),

            const SizedBox(height: 40),

            const Text(
              'Impostos (Simples Nacional / Nano)',
              style: TextStyle(fontWeight: FontWeight.bold, fontSize: 16),
            ),
            const SizedBox(height: 16),
            Row(
              mainAxisAlignment: MainAxisAlignment.spaceBetween,
              children: [
                Text(
                  'IBS (Imposto sobre Bens e Serviços)',
                  style: TextStyle(color: Colors.grey.shade600),
                ),
                const Text(
                  'R\$ 0,00',
                  style: TextStyle(fontWeight: FontWeight.bold),
                ),
              ],
            ),
            const SizedBox(height: 8),
            Row(
              mainAxisAlignment: MainAxisAlignment.spaceBetween,
              children: [
                Text(
                  'CBS (Contribuição sobre Bens e Serviços)',
                  style: TextStyle(color: Colors.grey.shade600),
                ),
                const Text(
                  'R\$ 0,00',
                  style: TextStyle(fontWeight: FontWeight.bold),
                ),
              ],
            ),

            const SizedBox(height: 40),

            ElevatedButton.icon(
              onPressed: () {
                final text =
                    'Nota Fiscal de Serviço\n\n'
                    'Tomador: ${invoice['tomador']}\n'
                    'Valor: R\$ ${invoice['valor'].toStringAsFixed(2)}\n'
                    'Data: ${invoice['date']}\n'
                    'Status: ${invoice['status']}\n\n'
                    'Emitido via NotaSim App.';
                Share.share(text);
              },
              icon: const Icon(Icons.share),
              label: const Text('Compartilhar Nota'),
            ),
            const SizedBox(height: 12),
            OutlinedButton.icon(
              onPressed: () {
                ScaffoldMessenger.of(context).showSnackBar(
                  const SnackBar(content: Text('Download Iniciado...')),
                );
              },
              icon: const Icon(Icons.file_download_outlined),
              label: const Text('Baixar XML / PDF'),
            ),
          ],
        ),
      ),
    );
  }
}

class _InfoRow extends StatelessWidget {
  final String label;
  final String value;

  const _InfoRow({required this.label, required this.value});

  @override
  Widget build(BuildContext context) {
    return Padding(
      padding: const EdgeInsets.symmetric(vertical: 12.0),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Text(
            label,
            style: TextStyle(color: Colors.grey.shade600, fontSize: 13),
          ),
          const SizedBox(height: 4),
          Text(
            value,
            style: const TextStyle(fontWeight: FontWeight.w600, fontSize: 16),
          ),
        ],
      ),
    );
  }
}
