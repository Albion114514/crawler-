// 页面加载完成后执行
window.addEventListener('DOMContentLoaded', () => {
    // 生成目录
    generateTableOfContents();

    // 目录点击事件
    addNavClickEvents();

    // 滚动监听，高亮当前章节
    addScrollSpy();

    // 返回顶部按钮
    addBackToTop();

    // 切换主题
    addThemeToggle();

    // 章节折叠/展开功能
    addChapterToggle();

    // 目录切换功能（移动端）
    addTocToggle();

    // 代码块复制功能
    addCodeCopyFunctionality();
});

// 生成目录
function generateTableOfContents() {
    // 文档1目录
    const document1 = document.getElementById('document1');
    const nav1 = document.getElementById('nav-document1');
    const chapters1 = document1.querySelectorAll('.chapter');

    chapters1.forEach((chapter, index) => {
        const title = chapter.querySelector('.chapter-title').firstChild.textContent.trim();
        const id = chapter.id;
        const li = document.createElement('li');
        const a = document.createElement('a');
        a.href = `#${id}`;
        a.textContent = title;
        li.appendChild(a);
        nav1.appendChild(li);
    });

    // 文档2目录
    const document2 = document.getElementById('document2');
    const nav2 = document.getElementById('nav-document2');
    const chapters2 = document2.querySelectorAll('.chapter');

    chapters2.forEach((chapter, index) => {
        const title = chapter.querySelector('.chapter-title').firstChild.textContent.trim();
        const id = chapter.id;
        const li = document.createElement('li');
        const a = document.createElement('a');
        a.href = `#${id}`;
        a.textContent = title;
        li.appendChild(a);
        nav2.appendChild(li);
    });
}

// 目录点击事件
function addNavClickEvents() {
    const navLinks = document.querySelectorAll('.nav-section a');

    navLinks.forEach(link => {
        link.addEventListener('click', (e) => {
            e.preventDefault();
            const targetId = link.getAttribute('href');
            const targetElement = document.querySelector(targetId);

            // 平滑滚动
            targetElement.scrollIntoView({ behavior: 'smooth' });

            // 确保目标章节是展开的
            const content = targetElement.querySelector('.chapter-content');
            if (content.classList.contains('collapsed')) {
                toggleChapter(targetElement);
            }

            // 更新导航状态
            updateNavActive(link);
        });
    });
}

// 更新导航活跃状态
function updateNavActive(activeLink) {
    // 移除所有活跃状态
    document.querySelectorAll('.nav-section a').forEach(link => {
        link.classList.remove('active');
    });

    // 添加当前活跃状态
    if (activeLink) {
        activeLink.classList.add('active');
    }
}

// 滚动监听，高亮当前章节
function addScrollSpy() {
    const chapters = document.querySelectorAll('.chapter');

    window.addEventListener('scroll', () => {
        const scrollPosition = window.scrollY + 100;
        let currentChapter = null;

        chapters.forEach((chapter) => {
            const chapterTop = chapter.offsetTop;
            const chapterHeight = chapter.offsetHeight;

            if (scrollPosition >= chapterTop && scrollPosition < chapterTop + chapterHeight) {
                currentChapter = chapter;
            }
        });

        if (currentChapter) {
            const chapterId = currentChapter.id;
            const navLink = document.querySelector(`.nav-section a[href="#${chapterId}"]`);
            updateNavActive(navLink);
        }
    });
}

// 返回顶部按钮
function addBackToTop() {
    const backToTopBtn = document.getElementById('backToTop');

    // 滚动到一定位置显示按钮
    window.addEventListener('scroll', () => {
        if (window.scrollY > 300) {
            backToTopBtn.style.display = 'block';
        } else {
            backToTopBtn.style.display = 'none';
        }
    });

    // 点击返回顶部
    backToTopBtn.addEventListener('click', () => {
        window.scrollTo({ top: 0, behavior: 'smooth' });
    });
}

// 切换主题
function addThemeToggle() {
    const toggleBtn = document.getElementById('toggleTheme');
    const body = document.body;

    // 检查本地存储中的主题
    const savedTheme = localStorage.getItem('theme');
    if (savedTheme === 'dark') {
        body.classList.add('dark-theme');
        toggleBtn.textContent = '切换为浅色主题';
    }

    // 切换主题
    toggleBtn.addEventListener('click', () => {
        body.classList.toggle('dark-theme');
        const isDark = body.classList.contains('dark-theme');
        localStorage.setItem('theme', isDark ? 'dark' : 'light');
        toggleBtn.textContent = isDark ? '切换为浅色主题' : '切换为深色主题';
    });
}

// 章节折叠/展开功能
function addChapterToggle() {
    const toggleButtons = document.querySelectorAll('.toggle-btn');
    const chapterContents = document.querySelectorAll('.chapter-content');

    // 初始化所有章节为展开状态
    chapterContents.forEach(content => {
        content.classList.add('expanded');
        content.classList.remove('collapsed');
    });

    // 为每个按钮添加点击事件
    toggleButtons.forEach(button => {
        button.addEventListener('click', () => {
            const chapter = button.closest('.chapter');
            toggleChapter(chapter);
        });

        // 章节标题点击也可以折叠/展开
        const chapterTitle = button.parentElement;
        chapterTitle.addEventListener('click', (e) => {
            // 避免点击按钮时触发两次
            if (e.target !== button) {
                const chapter = chapterTitle.closest('.chapter');
                toggleChapter(chapter);
            }
        });
    });
}

// 切换章节的折叠/展开状态
function toggleChapter(chapter) {
    const content = chapter.querySelector('.chapter-content');
    const button = chapter.querySelector('.toggle-btn');
    
    if (content.classList.contains('expanded')) {
        content.classList.remove('expanded');
        content.classList.add('collapsed');
        button.textContent = '▶';
    } else {
        content.classList.remove('collapsed');
        content.classList.add('expanded');
        button.textContent = '▼';
    }
}

// 目录切换功能（移动端）
function addTocToggle() {
    const toggleBtn = document.getElementById('toggleToc');
    const sidebar = document.getElementById('sidebar');

    // 检查屏幕宽度，初始化目录显示状态
    checkScreenSize();
    window.addEventListener('resize', checkScreenSize);

    toggleBtn.addEventListener('click', () => {
        sidebar.classList.toggle('hidden');
    });

    function checkScreenSize() {
        if (window.innerWidth <= 1024) {
            sidebar.classList.add('hidden');
        } else {
            sidebar.classList.remove('hidden');
        }
    }
}

// 代码块复制功能
function addCodeCopyFunctionality() {
    const codeBlocks = document.querySelectorAll('pre');

    codeBlocks.forEach(block => {
        // 创建复制按钮
        const copyBtn = document.createElement('button');
        copyBtn.className = 'copy-btn';
        copyBtn.textContent = '复制';
        
        // 添加到代码块
        block.appendChild(copyBtn);
        
        // 点击复制功能
        copyBtn.addEventListener('click', () => {
            const code = block.querySelector('code').textContent;
            navigator.clipboard.writeText(code).then(() => {
                copyBtn.textContent = '已复制';
                setTimeout(() => {
                    copyBtn.textContent = '复制';
                }, 2000);
            }).catch(err => {
                console.error('复制失败:', err);
                copyBtn.textContent = '复制失败';
                setTimeout(() => {
                    copyBtn.textContent = '复制';
                }, 2000);
            });
        });
    });
}