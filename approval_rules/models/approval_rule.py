from odoo import models, fields

class ApprovalRule(models.Model):
    _name = 'approval.rule'
    _description = 'Approval Rule'
    _order = 'level'

    name = fields.Char(required=True)
    level = fields.Integer(required=True, string="Approval Level")
    minimum_amount = fields.Monetary(
        required=True, 
        string="Minimum Amount", 
        currency_field='currency_id'
    )
    currency_id = fields.Many2one(
        'res.currency', 
        string='Currency', 
        required=True, 
        default=lambda self: self.env.company.currency_id
    )

    # We link to 'res.groups' (Odoo's standard security groups)
    approver_group_id = fields.Many2one(
        'res.groups', 
        string="Approver Group", 
        required=True,
        domain="[('category_id.name', '!=', 'Hidden')]" # Helper to filter groups
    )

    _sql_constraints = [
        ('level_uniq', 'unique(level, currency_id)', 'The approval level must be unique per currency!'),
    ]