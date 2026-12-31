# Mail and chatter

Add `mail` to `depends`, then:

```python
_inherit = ['mail.thread', 'mail.activity.mixin']
name = fields.Char(tracking=True)
```
and `<chatter/>` in the form.

| Task | Call |
|---|---|
| Post a message | `record.message_post(body=..., subtype_xmlid='mail.mt_note', partner_ids=[...])` |
| Followers | `record.message_subscribe(partner_ids=[...])` |
| Activity | `record.activity_schedule('mail.mail_activity_data_todo', date_deadline=d, summary=..., user_id=uid)` |
| Templated email | `env.ref('module.template').send_mail(res_id)` |

- `send_mail` queues by default; `force_send=True` sends at once.
- HTML bodies must be `Markup`; plain strings are escaped.
- 20.0 release notes add CC recipients (`partner_cc_ids` on `message_post`).
- SECURITY: templates render record data; restrict who can edit them and check who receives it.
- Testing: none of these calls is exercised by the bundled tests. Never send real mail from tests or a non-neutralized copy.

Sources: [mixins](https://www.odoo.com/documentation/20.0/developer/reference/backend/mixins.html), [mail_thread.py](https://github.com/odoo/odoo/blob/20.0/addons/mail/models/mail_thread.py). Related: [models](05-models-and-fields.md).
