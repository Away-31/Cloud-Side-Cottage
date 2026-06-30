/**
 * 搜索自动补全组件
 * 在搜索输入框下方显示文章标题建议
 */
export default () => ({
    // ==================== 状态 ====================
    query: '',
    suggestions: [],
    showDropdown: false,
    isLoading: false,
    selectedIndex: -1,
    abortController: null,

    // ==================== 初始化 ====================
    init() {
        // 监听键盘快捷键
        this.$watch('query', () => this.fetchSuggestions());
    },

    // ==================== 获取建议 ====================
    async fetchSuggestions() {
        const q = this.query.trim();
        if (q.length < 1) {
            this.suggestions = [];
            this.showDropdown = false;
            this.selectedIndex = -1;
            return;
        }

        // 取消上一次请求
        if (this.abortController) {
            this.abortController.abort();
        }
        this.abortController = new AbortController();

        this.isLoading = true;
        try {
            const response = await fetch(`/api/search/suggest/?q=${encodeURIComponent(q)}`, {
                signal: this.abortController.signal,
                headers: { 'Accept': 'application/json' }
            });
            if (!response.ok) throw new Error('Failed');
            const data = await response.json();
            this.suggestions = data.suggestions || [];
            this.showDropdown = this.suggestions.length > 0;
            this.selectedIndex = -1;
        } catch (err) {
            if (err.name !== 'AbortError') {
                this.suggestions = [];
                this.showDropdown = false;
            }
        } finally {
            this.isLoading = false;
        }
    },

    // ==================== 键盘导航 ====================
    onKeydown(event) {
        if (!this.showDropdown) return;

        switch (event.key) {
            case 'ArrowDown':
                event.preventDefault();
                this.selectedIndex = Math.min(this.selectedIndex + 1, this.suggestions.length - 1);
                break;
            case 'ArrowUp':
                event.preventDefault();
                this.selectedIndex = Math.max(this.selectedIndex - 1, 0);
                break;
            case 'Enter':
                if (this.selectedIndex >= 0) {
                    event.preventDefault();
                    this.selectSuggestion(this.selectedIndex);
                }
                break;
            case 'Escape':
                this.showDropdown = false;
                this.selectedIndex = -1;
                break;
        }
    },

    // ==================== 选择建议 ====================
    selectSuggestion(index) {
        const suggestion = this.suggestions[index];
        if (suggestion) {
            this.query = suggestion.title;
            this.showDropdown = false;
            // 跳转到文章详情页
            window.location.href = suggestion.url;
        }
    },

    // ==================== 高亮匹配文本 ====================
    highlightMatch(text) {
        if (!this.query.trim()) return text;
        const regex = new RegExp(`(${this.query.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')})`, 'gi');
        return text.replace(regex, '<mark class="bg-primary/20 text-primary rounded-sm px-0.5">$1</mark>');
    },
});
