# Copyright (c) 2026, Frappe Technologies Pvt. Ltd. and Contributors
# License: MIT. See LICENSE
"""Auth-styled message page for the login flow.

Used only by the sharpFocal login endpoints (`login_via_key`, `login_via_token`)
so an invalid or expired link is shown inside the branded auth shell instead of
the generic site-wide message page. The generic `www/message.html` is left
untouched for every other error in the framework.
"""

import frappe
from frappe.core.doctype.navbar_settings.navbar_settings import get_app_logo
from frappe.utils import strip_html_tags
from frappe.utils.html_utils import clean_html
from frappe.website.doctype.website_settings.website_settings import get_login_branding

no_cache = 1


def get_context(context):
	context.no_header = True
	context.no_breadcrumbs = True
	context.full_width = True
	context.logo = get_app_logo()
	context.update(get_login_branding())

	# Populated by frappe.respond_as_web_page(...)
	message_context = frappe._dict()
	if hasattr(frappe.local, "message"):
		message_context["header"] = frappe.local.message_title
		message_context["title"] = strip_html_tags(frappe.local.message_title)
		message_context["message"] = frappe.local.message
		if hasattr(frappe.local, "message_success"):
			message_context["success"] = frappe.local.message_success

	if not message_context.title:
		message_context.title = clean_html(frappe.form_dict.title)

	if not message_context.message:
		message_context.message = clean_html(frappe.form_dict.message)

	return message_context
