# -*- coding: utf-8 -*-
from odoo import models, fields, api, _


class ContractDashboard(models.TransientModel):
    _name = 'setraco.contract.dashboard'
    _description = 'Contract Dashboard (transient)'

    # Minimal transient model for dashboard display. No persistent fields required.
    name = fields.Char(string='Name', default='Dashboard')
    
    active_tender_count = fields.Integer(
        string='Active Tenders', compute='_compute_kpis')
    contract_count = fields.Integer(
        string='Contracts', compute='_compute_kpis')
    pending_md_count = fields.Integer(
        string='Pending MD', compute='_compute_kpis')
    overdue_claims_count = fields.Integer(
        string='Overdue Claims', compute='_compute_kpis')
    cost_alert_count = fields.Integer(
        string='Cost Alerts', compute='_compute_kpis')
    vop_open_count = fields.Integer(
        string='VOP Open', compute='_compute_kpis')

    def _compute_kpis(self):
        for rec in self:
            rec.active_tender_count = self.env['setraco.contract.tender'].search_count([
                ('state', 'not in', ['cancelled', 'handover'])
            ])
            rec.contract_count = self.env['setraco.contract.agreement'].search_count([
                ('state', 'in', ['active', 'claims', 'final_cert', 'maintenance'])
            ])
            rec.pending_md_count = self.env['setraco.contract.tender'].search_count([
                ('state', '=', 'md_review')
            ])
            rec.overdue_claims_count = self.env['setraco.contract.claim'].search_count([
                ('state', 'in', ['submitted', 'certified']),
                ('payment_due_date', '<', fields.Date.today())
            ])
            rec.cost_alert_count = self.env['setraco.contract.cost.alert'].search_count([
                ('state', '=', 'triggered')
            ])
            rec.vop_open_count = self.env['setraco.contract.vop'].search_count([
                ('state', '=', 'submitted')
            ])

    def action_open_active_tenders(self):
        return {
            'name': _('Active Tenders'),
            'type': 'ir.actions.act_window',
            'res_model': 'setraco.contract.tender',
            'view_mode': 'kanban,tree,form',
            'domain': [('state', 'not in', ['cancelled', 'handover'])],
            'context': {'search_default_active': 1},
            'target': 'current',
        }

    def action_open_contracts(self):
        return {
            'name': _('Contract Agreements'),
            'type': 'ir.actions.act_window',
            'res_model': 'setraco.contract.agreement',
            'view_mode': 'tree,form',
            'domain': [('state', 'in', ['active', 'claims', 'final_cert', 'maintenance'])],
            'target': 'current',
        }

    def action_open_pending_md(self):
        return {
            'name': _('Tenders Pending MD Approval'),
            'type': 'ir.actions.act_window',
            'res_model': 'setraco.contract.tender',
            'view_mode': 'tree,form',
            'domain': [('state', '=', 'md_review')],
            'target': 'current',
        }

    def action_open_overdue_claims(self):
        return {
            'name': _('Overdue Claims Certificates'),
            'type': 'ir.actions.act_window',
            'res_model': 'setraco.contract.claim',
            'view_mode': 'tree,form',
            'domain': [('state', 'in', ['submitted', 'certified']), ('payment_due_date', '<', fields.Date.today())],
            'target': 'current',
        }

    def action_open_cost_alerts(self):
        return {
            'name': _('Triggered Cost Alerts'),
            'type': 'ir.actions.act_window',
            'res_model': 'setraco.contract.cost.alert',
            'view_mode': 'tree,form',
            'domain': [('state', '=', 'triggered')],
            'target': 'current',
        }

    def action_open_vop_pending(self):
        return {
            'name': _('Pending Variation of Price (VOP)'),
            'type': 'ir.actions.act_window',
            'res_model': 'setraco.contract.vop',
            'view_mode': 'tree,form',
            'domain': [('state', '=', 'submitted')],
            'target': 'current',
        }

