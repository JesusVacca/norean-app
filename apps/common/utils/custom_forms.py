from django import forms
from django.utils.safestring import mark_safe


class BaseFormMixin:
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._load_style()

    def as_custom_form(self):
        html = ''
        for field_name, field in self.fields.items():
            bound_field = self[field_name]
            html +=f'''
                <div class="form__group">
                    <label for="{bound_field.id_for_label}" data-required="{bound_field.field.required}"  class="form__label">
                        {bound_field.label}
                    </label>
                    {bound_field}
                </div>
            '''
        return mark_safe(html)

    def _load_style(self):
        for name, field in self.fields.items():
            classes = 'form__input'
            if self.errors.get(name):
                classes += ' form__input--error'
            field.widget.attrs['class'] = classes

class BaseModelForm(BaseFormMixin,forms.ModelForm):
    pass

class BaseForm(BaseFormMixin,forms.Form):
    pass





