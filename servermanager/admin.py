from django.contrib import admin
from django.contrib import messages
from django.core.mail import EmailMultiAlternatives
from django.conf import settings
from django.utils.safestring import mark_safe
from django.utils.html import strip_tags

from .models import commands, EmailSendLog


# ── 命令管理 ──
class CommandsAdmin(admin.ModelAdmin):
    list_display = ('title', 'command', 'describe')
    search_fields = ('title', 'command')


# ── 邮件发送记录管理 ──
@admin.action(description='📨 重新发送选中的失败邮件')
def resend_emails(modeladmin, request, queryset):
    failed = queryset.filter(send_result=False)
    success_count = 0
    for log in failed:
        try:
            msg = EmailMultiAlternatives(
                log.title,
                log.content,
                from_email=settings.DEFAULT_FROM_EMAIL,
                to=log.emailto.split(','),
            )
            msg.content_subtype = 'html'
            result = msg.send()
            log.send_result = result > 0
            if result > 0:
                log.error_message = ''
                success_count += 1
            log.save()
        except Exception as e:
            log.error_message = str(e)[:2000]
            log.send_result = False
            log.save()
    modeladmin.message_user(
        request,
        f'成功重发 {success_count}/{failed.count()} 封邮件',
        messages.SUCCESS,
    )


@admin.action(description='🗑️ 清空30天前的发送记录')
def clean_old_logs(modeladmin, request, queryset):
    from django.utils.timezone import now
    from datetime import timedelta
    cutoff = now() - timedelta(days=30)
    old = EmailSendLog.objects.filter(creation_time__lt=cutoff)
    count = old.count()
    old.delete()
    modeladmin.message_user(
        request,
        f'已清空 {count} 条30天前的记录',
        messages.SUCCESS,
    )


class EmailSendLogAdmin(admin.ModelAdmin):
    list_display = (
        'colored_status',
        'title',
        'emailto',
        'creation_time',
        'error_preview',
    )
    list_display_links = ('title',)
    list_filter = ('send_result', 'creation_time')
    search_fields = ('emailto', 'title', 'error_message')
    date_hierarchy = 'creation_time'
    list_per_page = 20

    readonly_fields = (
        'title',
        'emailto',
        'send_result',
        'error_message',
        'creation_time',
        'content_preview',
    )

    fieldsets = (
        ('📮 基本信息', {
            'fields': ('title', 'emailto', 'send_result', 'creation_time'),
        }),
        ('📄 邮件内容预览', {
            'fields': ('content_preview',),
            'classes': ('wide',),
        }),
        ('❌ 错误信息', {
            'fields': ('error_message',),
            'classes': ('collapse',),
        }),
    )

    actions = (resend_emails, clean_old_logs)

    # ── 自定义列 ──

    @admin.display(description='状态', ordering='send_result')
    def colored_status(self, obj):
        if obj.send_result:
            return mark_safe(
                '<span style="display:inline-flex;align-items:center;gap:4px;'
                'background:#dcfce7;color:#166534;padding:2px 10px;'
                'border-radius:999px;font-size:12px;font-weight:600;">'
                '✓ 成功</span>'
            )
        return mark_safe(
            '<span style="display:inline-flex;align-items:center;gap:4px;'
            'background:#fef2f2;color:#991b1b;padding:2px 10px;'
            'border-radius:999px;font-size:12px;font-weight:600;">'
            '✗ 失败</span>'
        )

    @admin.display(description='错误信息')
    def error_preview(self, obj):
        if not obj.error_message:
            return '—'
        ellipsis = '…' if len(obj.error_message) > 60 else ''
        return mark_safe(
            '<span title="%s" '
            'style="color:#dc2626;font-size:12px;cursor:help;'
            'max-width:200px;display:inline-block;overflow:hidden;'
            'text-overflow:ellipsis;white-space:nowrap;">'
            '%s%s</span>'
            % (obj.error_message, obj.error_message[:60], ellipsis)
        )

    @admin.display(description='邮件内容 (HTML)')
    def content_preview(self, obj):
        text = strip_tags(obj.content)
        preview = text[:300]
        truncated_note = ''
        if len(text) > 300:
            truncated_note = '<div style="margin-top:8px;color:#94a3b8;font-size:11px;">…内容较长，已截取前300字</div>'
        return mark_safe(
            '<div style="background:#f8fafc;padding:16px;border-radius:8px;'
            'border:1px solid #e2e8f0;max-height:400px;overflow-y:auto;'
            'font-size:13px;line-height:1.6;">'
            '<div style="margin-bottom:8px;color:#64748b;font-size:11px;">'
            'HTML邮件，纯文本预览：</div>'
            '<div style="white-space:pre-wrap;">%s</div>'
            '%s'
            '</div>' % (preview, truncated_note)
        )

    def has_add_permission(self, request):
        return False
