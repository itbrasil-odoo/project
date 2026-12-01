# Copyright 2026 IT Brasil
# License LGPL-3.0 or later (https://www.gnu.org/licenses/lgpl).

from odoo import fields, models


class ProjectProject(models.Model):
    _inherit = "project.project"

    show_subtasks_in_pipeline = fields.Boolean(
        string="Sub-tasks in Pipeline",
        help="Show every sub-task of this project as its own card in the "
        "kanban, in its own stage, for all users.",
    )
