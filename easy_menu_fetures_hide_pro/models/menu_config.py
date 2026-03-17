from odoo import models, fields, api

class EasyMenuConfig(models.Model):
    _name = 'easy.menu.config'
    _description = 'User Wise Menu Hider'

    user_id = fields.Many2one('res.users', string="User", required=True)
    
    # --- SALES MODULE FEATURES ---
    hide_sales_quotations = fields.Boolean("Hide Quotations")
    hide_sales_orders = fields.Boolean("Hide Orders")
    hide_sales_teams = fields.Boolean("Hide Sales Teams")
    hide_sales_customers = fields.Boolean("Hide Customers")
    hide_sales_to_invoice = fields.Boolean("Hide Orders to Invoice")
    hide_sales_upsell = fields.Boolean("Hide Orders to Upsell")
    hide_sales_products_main = fields.Boolean("Hide Products & Variants")
    hide_sales_pricelists = fields.Boolean("Hide Pricelists")
    hide_sales_loyalty = fields.Boolean("Hide Discount & Loyalty")
    hide_sales_gift_cards = fields.Boolean("Hide Gift Cards & eWallet")
    hide_sales_reporting = fields.Boolean("Hide All Sales Reporting")
    hide_sales_config_settings = fields.Boolean("Hide Sales Settings")
    hide_sales_config_shipping = fields.Boolean("Hide Delivery Methods")
    hide_sales_config_payments = fields.Boolean("Hide Online Payments/Providers")

    hide_sales_config = fields.Boolean("Hide Sales Configuration")
    hide_purchase_config = fields.Boolean("Hide Purchase Configuration")
    hide_inventory_config = fields.Boolean("Hide Inventory Configuration")
    hide_accounting_config = fields.Boolean("Hide Accounting Configuration")

    @api.model_create_multi
    def create(self, vals_list):
        res = super(EasyMenuConfig, self).create(vals_list)
        self.env.registry.clear_cache()
        return res

    def write(self, vals):
        res = super(EasyMenuConfig, self).write(vals)
        self.env.registry.clear_cache()
        return res

    def unlink(self):
        res = super(EasyMenuConfig, self).unlink()
        self.env.registry.clear_cache()
        return res

class IrUiMenu(models.Model):
    _inherit = 'ir.ui.menu'

    @api.model
    def search(self, args, offset=0, limit=None, order=None):
        menus = super(IrUiMenu, self).search(args, offset=offset, limit=limit, order=order)
        
        # Administrator বা সুপার-ইউজারদের জন্য হাইড লজিক কাজ করবে না যাতে সিস্টেম ব্লক না হয়
        if self.env.user.id == 1 or self.env.user.has_group('base.group_system'):
            return menus

        user_config = self.env['easy.menu.config'].sudo().search([('user_id', '=', self.env.user.id)], limit=1)
        if not user_config:
            return menus

        hidden_xml_ids = []
        if user_config.hide_sales_quotations: hidden_xml_ids.append('sale.menu_sale_quotations')
        if user_config.hide_sales_orders: hidden_xml_ids.append('sale.menu_sale_order')
        if user_config.hide_sales_customers: 
            hidden_xml_ids.append('account.menu_account_customer')
            hidden_xml_ids.append('sale.res_partner_menu_customer')
        if user_config.hide_sales_reporting: hidden_xml_ids.append('sale.menu_sale_report')
        if user_config.hide_purchase_config: hidden_xml_ids.append('purchase.menu_purchase_config')
        if user_config.hide_inventory_config: hidden_xml_ids.append('stock.menu_stock_config_settings')
        if user_config.hide_accounting_config: hidden_xml_ids.append('account.menu_finance_configuration')

        hidden_ids = []
        for xml_id in hidden_xml_ids:
            try:
                menu = self.env.ref(xml_id, raise_if_not_found=False)
                if menu:
                    hidden_ids.append(menu.id)
            except:
                continue

        if hidden_ids:
            menus = menus.filtered(lambda m: m.id not in hidden_ids)
                
        return menus