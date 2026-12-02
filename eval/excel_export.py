"""Utilitário para exportar resultados de avaliação para planilhas Excel (.xlsx) formatadas."""
import math
from typing import Any, Dict, List
from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter


def export_bateria_20_xlsx(summary: Dict[str, Any], xlsx_path: str) -> None:
    """Exporta os resultados da bateria de 20 cenários para arquivo Excel (.xlsx) legível."""
    wb = Workbook()
    ws = wb.active
    ws.title = "Bateria 20 Cenas"

    header_fill = PatternFill(start_color="0F172A", end_color="0F172A", fill_type="solid")
    header_font = Font(name="Calibri", size=11, bold=True, color="FFFFFF")
    summary_fill = PatternFill(start_color="E2E8F0", end_color="E2E8F0", fill_type="solid")
    summary_font = Font(name="Calibri", size=11, bold=True, color="0F172A")
    zebra_fill = PatternFill(start_color="F8FAFC", end_color="F8FAFC", fill_type="solid")
    ok_fill = PatternFill(start_color="DCFCE7", end_color="DCFCE7", fill_type="solid")
    ok_font = Font(name="Calibri", size=10, bold=True, color="166534")
    err_fill = PatternFill(start_color="FEE2E2", end_color="FEE2E2", fill_type="solid")
    err_font = Font(name="Calibri", size=10, bold=True, color="991B1B")
    body_font = Font(name="Calibri", size=10, color="1E293B")
    thin_border = Border(
        left=Side(style="thin", color="CBD5E1"),
        right=Side(style="thin", color="CBD5E1"),
        top=Side(style="thin", color="CBD5E1"),
        bottom=Side(style="thin", color="CBD5E1"),
    )

    # Linha de resumo no topo
    ws.merge_cells("A1:H1")
    ws["A1"] = (
        f"PIOR - Bateria de 20 Cenários | Total: {summary.get('total_cenas', 20)} | "
        f"Acertos: {summary.get('acertos', 0)} | Divergências: {summary.get('erros', 0)} | "
        f"Taxa de Acerto: {summary.get('taxa_acerto_pct', 0)}%"
    )
    ws["A1"].fill = summary_fill
    ws["A1"].font = summary_font
    ws["A1"].alignment = Alignment(horizontal="left", vertical="center", indent=1)
    ws.row_dimensions[1].height = 28

    headers = [
        "ID",
        "Categoria",
        "Pergunta",
        "Palavra-Chave Esperada",
        "Resultado",
        "Correto",
        "Duração (ms)",
        "Resposta Obtida",
    ]
    ws.append(headers)
    ws.row_dimensions[2].height = 24
    for col_idx in range(1, len(headers) + 1):
        cell = ws.cell(row=2, column=col_idx)
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        cell.border = thin_border

    col_widths = [6, 20, 42, 24, 22, 10, 14, 65]
    for idx, width in enumerate(col_widths, start=1):
        ws.column_dimensions[get_column_letter(idx)].width = width

    for row_idx, item in enumerate(summary.get("detalhes", []), start=3):
        values = [
            item.get("id"),
            item.get("tipo", ""),
            item.get("pergunta", ""),
            item.get("palavra_chave_esperada", ""),
            item.get("resultado", ""),
            "Sim" if item.get("correto") else "Não",
            item.get("duracao_ms", 0),
            item.get("resposta_obtida", ""),
        ]
        ws.append(values)

        is_ok = bool(item.get("correto"))
        resposta_len = len(str(item.get("resposta_obtida", "")))
        lines = max(1, math.ceil(resposta_len / 58))
        ws.row_dimensions[row_idx].height = max(22, lines * 16 + 8)

        for col_idx in range(1, len(values) + 1):
            cell = ws.cell(row=row_idx, column=col_idx)
            cell.border = thin_border
            if col_idx in (1, 5, 6, 7):
                cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
            else:
                cell.alignment = Alignment(horizontal="left", vertical="center", wrap_text=True)

            if col_idx == 5:
                cell.fill = ok_fill if is_ok else err_fill
                cell.font = ok_font if is_ok else err_font
            else:
                cell.font = body_font
                if row_idx % 2 == 0:
                    cell.fill = zebra_fill

    ws.freeze_panes = "A3"
    wb.save(xlsx_path)


def export_latencia_30_xlsx(summary: Dict[str, Any], xlsx_path: str) -> None:
    """Exporta as 30 medições de latência para arquivo Excel (.xlsx) legível."""
    wb = Workbook()
    ws = wb.active
    ws.title = "Latencia 30 Interacoes"

    header_fill = PatternFill(start_color="0F172A", end_color="0F172A", fill_type="solid")
    header_font = Font(name="Calibri", size=11, bold=True, color="FFFFFF")
    summary_fill = PatternFill(start_color="E2E8F0", end_color="E2E8F0", fill_type="solid")
    summary_font = Font(name="Calibri", size=11, bold=True, color="0F172A")
    zebra_fill = PatternFill(start_color="F8FAFC", end_color="F8FAFC", fill_type="solid")
    body_font = Font(name="Calibri", size=10, color="1E293B")
    thin_border = Border(
        left=Side(style="thin", color="CBD5E1"),
        right=Side(style="thin", color="CBD5E1"),
        top=Side(style="thin", color="CBD5E1"),
        bottom=Side(style="thin", color="CBD5E1"),
    )

    ws.merge_cells("A1:F1")
    ws["A1"] = (
        f"PIOR - Benchmark de Latência (30 Interações) | "
        f"Sucessos: {summary.get('sucessos', 0)}/{summary.get('total_testes', 30)} | "
        f"Média Servidor: {summary.get('latencia_media_servidor_ms', 0)} ms | "
        f"Média Total: {summary.get('roundtrip_medio_ms', 0)} ms"
    )
    ws["A1"].fill = summary_fill
    ws["A1"].font = summary_font
    ws["A1"].alignment = Alignment(horizontal="left", vertical="center", indent=1)
    ws.row_dimensions[1].height = 28

    headers = [
        "Iteração",
        "Prompt",
        "Latência Servidor (ms)",
        "Tempo Total Roundtrip (ms)",
        "Backend",
        "Status",
    ]
    ws.append(headers)
    ws.row_dimensions[2].height = 24
    for col_idx in range(1, len(headers) + 1):
        cell = ws.cell(row=2, column=col_idx)
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        cell.border = thin_border

    col_widths = [10, 44, 22, 26, 28, 12]
    for idx, width in enumerate(col_widths, start=1):
        ws.column_dimensions[get_column_letter(idx)].width = width

    for row_idx, item in enumerate(summary.get("dados", []), start=3):
        values = [
            item.get("iteracao"),
            item.get("prompt", ""),
            item.get("latencia_servidor_ms", 0),
            item.get("tempo_total_roundtrip_ms", 0),
            item.get("backend", ""),
            item.get("status", ""),
        ]
        ws.append(values)
        ws.row_dimensions[row_idx].height = 22
        for col_idx in range(1, len(values) + 1):
            cell = ws.cell(row=row_idx, column=col_idx)
            cell.border = thin_border
            cell.font = body_font
            cell.alignment = Alignment(
                horizontal="center" if col_idx in (1, 3, 4, 6) else "left",
                vertical="center",
                wrap_text=True,
            )
            if row_idx % 2 == 0:
                cell.fill = zebra_fill

    ws.freeze_panes = "A3"
    wb.save(xlsx_path)
