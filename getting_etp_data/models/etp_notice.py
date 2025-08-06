# -*- coding: utf-8 -*-

from odoo import _, models, fields


class ETPNotification(models.Model):
    _name = "etp.notice"
    _description = "Notifications from the ETP"

    name = fields.Char(
        string="Number",
    )
    submission_date = fields.Date(
        string="Date from",
    )
    inn = fields.Char(
        string="INN",
    )
    state = fields.Selection(
        string="State",
        selection=[
            ("draft", "Draft"),
            ("done", "Done"),
            ("failed", "Failed"),
            ("other", "Other"),
        ],
        required=True,
    )
    lot_ids = fields.One2many(
        string="Lot's",
        comodel_name="notice.lot",
        inverse_name="notice_id",
    )


class NoticeLot(models.Model):
    _name = "notice.lot"

    # BASIC FIELDS
    number = fields.Char(
        string="Number",
        required=True,
    )
    name = fields.Char(
        string="Name",
    )
    notice_id = fields.Many2one(
        string="Notice",
        comodel_name="etp.notice",
        required=True,
    )

    # FINISHED STATE VISIBLE FIELDS
    state = fields.Selection(
        string="State",
        selection=[
            ("draft", "Draft"),
            ("finished", "Finished"),
            ("failed", "Failed"),
            ("done", "Done"),
            ("canceled", "Canceled"),
            ("other", "Other"),
        ],
        default="draft",
        required=True,
    )

    # FAILED STATE VISIBLE FIELDS
    failed_reason = fields.Text(
        string="Failed Reason",
    )
    participant_information = fields.Text(
        string="Participant Information",
    )

    # DONE STATE VISIBLE FIELDS
    winner_1 = fields.Char(
        string="Lot winner",
    )
    winner_2 = fields.Char(
        string="Second place",
    )
    protocols = fields.Text(
        string="Protocols",
    )

    # CANCELED/DONE STATE VISIBLE FIELDS
    attachment_ids = fields.Many2many(
        comodel_name="ir.attachment",
        string="Attachments",
    )
    documents_test_field = fields.Text(  # Field for test only
        string="Documents",
    )
