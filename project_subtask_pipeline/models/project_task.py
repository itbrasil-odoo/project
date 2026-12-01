# Copyright 2026 IT Brasil
# License LGPL-3.0 or later (https://www.gnu.org/licenses/lgpl).

from odoo import api, models


class ProjectTask(models.Model):
    _inherit = "project.task"

    @api.depends("project_id.show_subtasks_in_pipeline")
    def _compute_display_in_project(self):
        res = super()._compute_display_in_project()
        self._show_in_flagged_pipeline()
        return res

    def _inverse_parent_id(self):
        res = super()._inverse_parent_id()
        self._show_in_flagged_pipeline()
        return res

    def _show_in_flagged_pipeline(self):
        for task in self:
            if task.project_id.show_subtasks_in_pipeline and not task.display_in_project:
                task.display_in_project = True

    def action_archive(self):
        # Core only archives the sub-tasks hidden from the pipeline; keep
        # archiving the ones this module made visible, as without it.
        shown = self.child_ids.filtered(
            lambda child: child.active
            and child.project_id.show_subtasks_in_pipeline
            and child.project_id == child.parent_id.project_id
        )
        if shown:
            shown.action_archive()
        return super().action_archive()
