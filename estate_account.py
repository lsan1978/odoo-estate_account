from odoo import fields, models, api, Command
from odoo.exceptions import UserError , ValidationError
from datetime import date
from dateutil.relativedelta import relativedelta



class EstateAccount(models.Model):
    #_name = "estate.account"
    #_description = "Estate - Account (Invoicing) Link Module"

    _inherit="estate.property"

    def action_set_property_as_sold(self):
        #print("Hello !!")
        company_id = self.env.company.id
        journal = self.env['account.journal'].search([('company_id', '=', company_id)], limit=1)
        #compte_revenu = self.env['account.account'].search([('company_id', '=', company_id)], limit=1)
        values = {
            #'ref': self.client_order_ref or '',
            'move_type': 'out_invoice',
            #'narration': self.note,
            #'currency_id': self.pricelist_id.currency_id.id,
            #'campaign_id': self.campaign_id.id,
            #'medium_id': self.medium_id.id,
            #'source_id': self.source_id.id,
            #'invoice_user_id': self.user_id and self.user_id.id,
            #'team_id': self.team_id.id,
            'partner_id': self.buyer.id,
            'invoice_date': fields.Date.today(),
            'invoice_date_due': date.today()+relativedelta(months=1),
            #'partner_shipping_id': self.partner_shipping_id.id,
            #'fiscal_position_id': (self.fiscal_position_id or self.fiscal_position_id.get_fiscal_position(self.partner_invoice_id.id)).id,
            #'partner_bank_id': self.company_id.partner_id.bank_ids[:1].id,
            'journal_id': journal.id,  # company comes from the journal
            #'invoice_origin': self.name,
            #'invoice_payment_term_id': self.payment_term_id.id,
            #'payment_reference': self.reference,
            #'transaction_ids': [(6, 0, self.transaction_ids.ids)],
            #'company_id': self.company_id.id,
            'invoice_line_ids': [
                Command.create({
                    "name" : "Real estate company commission",
                    "quantity" : "1",
                    "price_unit": (self.selling_price) * 0.06,
                    #"account_id" : compte_revenu.id,
                }),
                Command.create({
                    "name" : "Administrative fees",
                    "quantity" : "1",
                    "price_unit": "100",
                    #"account_id" : compte_revenu.id,
                })
            ],
            
        }
        self.env['account.move'].create(values)
        return super().action_set_property_as_sold()