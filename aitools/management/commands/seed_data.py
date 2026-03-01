"""
Management command to seed TechPulse database with sample AI tools and news articles.
Usage: py -3.12 manage.py seed_data
"""
from datetime import date
from django.core.management.base import BaseCommand
from aitools.models import Category, AITool
from technews.models import NewsArticle


class Command(BaseCommand):
    help = 'Seed the database with sample AI tools and tech news articles'

    def handle(self, *args, **options):
        self.stdout.write(self.style.NOTICE('🌱 Seeding database...'))

        # --- Categories ---
        categories_data = [
            {'name': 'Chatbot', 'icon': '💬', 'description': 'Conversational AI assistants and chatbots'},
            {'name': 'Image Generation', 'icon': '🎨', 'description': 'AI tools for generating and editing images'},
            {'name': 'Code Assistant', 'icon': '💻', 'description': 'AI-powered coding and development tools'},
            {'name': 'Writing & Content', 'icon': '✍️', 'description': 'AI tools for writing, summarization, and content creation'},
            {'name': 'Video & Audio', 'icon': '🎬', 'description': 'AI tools for video generation and audio processing'},
            {'name': 'Research & Analysis', 'icon': '🔬', 'description': 'AI tools for data analysis and research assistance'},
        ]
        categories = {}
        for data in categories_data:
            cat, created = Category.objects.get_or_create(
                name=data['name'],
                defaults={'icon': data['icon'], 'description': data['description']}
            )
            categories[data['name']] = cat
            status = 'created' if created else 'exists'
            self.stdout.write(f"  Category: {cat.name} [{status}]")

        # --- AI Tools ---
        tools_data = [
            {
                'name': 'ChatGPT',
                'company': 'OpenAI',
                'category': 'Chatbot',
                'description': 'ChatGPT is an AI-powered chatbot developed by OpenAI. It uses the GPT-4 architecture to generate human-like text responses. ChatGPT can assist with writing, coding, analysis, math, and creative tasks. It supports plugins, image understanding, and browsing capabilities.',
                'website': 'https://chat.openai.com',
                'logo_url': 'https://upload.wikimedia.org/wikipedia/commons/thumb/0/04/ChatGPT_logo.svg/512px-ChatGPT_logo.svg.png',
                'is_trending': True,
                'rating': 4.8,
            },
            {
                'name': 'Gemini',
                'company': 'Google DeepMind',
                'category': 'Chatbot',
                'description': 'Gemini is Google DeepMind\'s most capable AI model. It is natively multimodal — understanding text, images, audio, video, and code. Gemini powers Google\'s AI products and is available through the Gemini app and API.',
                'website': 'https://gemini.google.com',
                'logo_url': 'https://upload.wikimedia.org/wikipedia/commons/thumb/8/8a/Google_Gemini_logo.svg/512px-Google_Gemini_logo.svg.png',
                'is_trending': True,
                'rating': 4.7,
            },
            {
                'name': 'Claude',
                'company': 'Anthropic',
                'category': 'Chatbot',
                'description': 'Claude is an AI assistant created by Anthropic that is helpful, harmless, and honest. It excels at thoughtful analysis, creative writing, coding, and summarization. Claude is designed with safety as a core principle.',
                'website': 'https://claude.ai',
                'logo_url': 'https://upload.wikimedia.org/wikipedia/commons/thumb/7/78/Anthropic_logo.svg/512px-Anthropic_logo.svg.png',
                'is_trending': True,
                'rating': 4.7,
            },
            {
                'name': 'Midjourney',
                'company': 'Midjourney Inc.',
                'category': 'Image Generation',
                'description': 'Midjourney is an AI image generation tool accessed through Discord. It creates stunning, artistic images from text prompts. Known for its high aesthetic quality, Midjourney is popular among artists, designers, and creative professionals.',
                'website': 'https://midjourney.com',
                'logo_url': 'https://upload.wikimedia.org/wikipedia/commons/thumb/e/e6/Midjourney_Emblem.png/512px-Midjourney_Emblem.png',
                'is_trending': True,
                'rating': 4.6,
            },
            {
                'name': 'DALL·E 3',
                'company': 'OpenAI',
                'category': 'Image Generation',
                'description': 'DALL·E 3 is OpenAI\'s latest text-to-image generation model. It produces highly detailed images from natural language descriptions and is integrated directly into ChatGPT for seamless creative workflows.',
                'website': 'https://openai.com/dall-e-3',
                'logo_url': 'https://upload.wikimedia.org/wikipedia/commons/thumb/0/04/ChatGPT_logo.svg/512px-ChatGPT_logo.svg.png',
                'is_trending': False,
                'rating': 4.5,
            },
            {
                'name': 'GitHub Copilot',
                'company': 'GitHub / Microsoft',
                'category': 'Code Assistant',
                'description': 'GitHub Copilot is an AI pair programmer that suggests code completions, entire functions, and documentation as you type. Built on OpenAI Codex, it supports dozens of languages and integrates with VS Code and JetBrains IDEs.',
                'website': 'https://github.com/features/copilot',
                'logo_url': 'https://github.githubassets.com/assets/GitHub-Mark-ea2971cee799.png',
                'is_trending': True,
                'rating': 4.6,
            },
            {
                'name': 'Jasper AI',
                'company': 'Jasper',
                'category': 'Writing & Content',
                'description': 'Jasper AI is an AI content platform designed for marketing teams. It generates blog posts, social media content, emails, and ad copy. Jasper offers brand voice customization and integrates with popular marketing tools.',
                'website': 'https://www.jasper.ai',
                'logo_url': '',
                'is_trending': False,
                'rating': 4.3,
            },
            {
                'name': 'Runway ML',
                'company': 'Runway',
                'category': 'Video & Audio',
                'description': 'Runway ML is an AI-powered creative suite for video generation, editing, and visual effects. Its Gen-2 model can generate videos from text or images, making it a leading tool for AI filmmaking and content creation.',
                'website': 'https://runwayml.com',
                'logo_url': '',
                'is_trending': True,
                'rating': 4.4,
            },
            {
                'name': 'Perplexity AI',
                'company': 'Perplexity',
                'category': 'Research & Analysis',
                'description': 'Perplexity AI is an AI-powered search engine that provides direct, sourced answers to questions. It combines large language models with real-time web search to deliver accurate and up-to-date information with citations.',
                'website': 'https://www.perplexity.ai',
                'logo_url': '',
                'is_trending': True,
                'rating': 4.5,
            },
            {
                'name': 'Cursor',
                'company': 'Anysphere',
                'category': 'Code Assistant',
                'description': 'Cursor is an AI-first code editor built as a fork of VS Code. It features intelligent code completion, chat-based editing, and codebase-aware AI assistance. Cursor helps developers write, refactor, and debug code faster.',
                'website': 'https://cursor.sh',
                'logo_url': '',
                'is_trending': True,
                'rating': 4.5,
            },
        ]
        tools = {}
        for data in tools_data:
            cat = categories[data.pop('category')]
            tool, created = AITool.objects.get_or_create(
                name=data['name'],
                defaults={**data, 'category': cat}
            )
            tools[tool.name] = tool
            status = 'created' if created else 'exists'
            self.stdout.write(f"  Tool: {tool.name} [{status}]")

        # --- News Articles ---
        news_data = [
            {
                'title': 'OpenAI Launches GPT-5 with Enhanced Reasoning Capabilities',
                'content': 'OpenAI has officially unveiled GPT-5, the latest iteration of its flagship language model. The new model demonstrates significant improvements in logical reasoning, mathematical problem-solving, and multi-step task completion. GPT-5 achieves near-human performance on several academic benchmarks and introduces a new "deep thinking" mode for complex analytical tasks. The model is now available through ChatGPT Plus and the API.',
                'source': 'TechCrunch',
                'source_url': 'https://techcrunch.com',
                'image_url': 'https://images.unsplash.com/photo-1677442136019-21780ecad995?w=800',
                'published_date': date(2026, 2, 28),
                'tools': ['ChatGPT'],
            },
            {
                'title': 'Google DeepMind Integrates Gemini 2.0 Across All Google Products',
                'content': 'Google has announced the integration of Gemini 2.0 across its entire product suite, including Search, Gmail, Docs, and Android. The upgrade brings enhanced multimodal understanding, allowing users to interact with AI using text, images, and voice seamlessly across all Google services. The company claims a 40% improvement in response quality and accuracy.',
                'source': 'The Verge',
                'source_url': 'https://theverge.com',
                'image_url': 'https://images.unsplash.com/photo-1573804633927-bfcbcd909acd?w=800',
                'published_date': date(2026, 2, 25),
                'tools': ['Gemini'],
            },
            {
                'title': 'GitHub Copilot X Revolutionizes Software Development with AI Agents',
                'content': 'GitHub has launched Copilot X, a major upgrade that introduces autonomous AI agents capable of handling entire development workflows. The new features include automated pull request reviews, issue triage, and full-stack code generation. Copilot X can now understand entire repositories and make complex, multi-file changes based on natural language instructions.',
                'source': 'Wired',
                'source_url': 'https://wired.com',
                'image_url': 'https://images.unsplash.com/photo-1555066931-4365d14bab8c?w=800',
                'published_date': date(2026, 2, 22),
                'tools': ['GitHub Copilot', 'ChatGPT'],
            },
            {
                'title': 'Midjourney V7 Sets New Standard for AI Art with Photorealistic Output',
                'content': 'Midjourney has released version 7 of its AI image generator, achieving unprecedented levels of photorealism and artistic control. The new model supports 8K resolution output, precise character consistency across multiple images, and advanced style transfer capabilities. Artists and designers are praising the update as a game-changer for creative workflows.',
                'source': 'Ars Technica',
                'source_url': 'https://arstechnica.com',
                'image_url': 'https://images.unsplash.com/photo-1547036967-23d11aacaee0?w=800',
                'published_date': date(2026, 2, 20),
                'tools': ['Midjourney', 'DALL·E 3'],
            },
            {
                'title': 'Anthropic Raises $5 Billion as Claude Surpasses 100 Million Users',
                'content': 'Anthropic, the AI safety company behind Claude, has completed a $5 billion funding round led by Google and Salesforce. The investment comes as Claude surpasses 100 million monthly active users, making it one of the fastest-growing AI platforms. Anthropic plans to use the funding to advance AI safety research and scale its computing infrastructure.',
                'source': 'Reuters',
                'source_url': 'https://reuters.com',
                'image_url': 'https://images.unsplash.com/photo-1620712943543-bcc4688e7485?w=800',
                'published_date': date(2026, 2, 18),
                'tools': ['Claude'],
            },
            {
                'title': 'Cursor AI Editor Reaches 10 Million Developers, Challenges VS Code Dominance',
                'content': 'Cursor, the AI-native code editor, has reached 10 million active developers, positioning itself as a serious challenger to VS Code. The editor\'s deep AI integration, including codebase-aware completions and natural language editing commands, has attracted developers looking for more intelligent coding environments. Anysphere, the company behind Cursor, has raised $400 million at a $2.5 billion valuation.',
                'source': 'Bloomberg',
                'source_url': 'https://bloomberg.com',
                'image_url': 'https://images.unsplash.com/photo-1461749280684-dccba630e2f6?w=800',
                'published_date': date(2026, 2, 15),
                'tools': ['Cursor', 'GitHub Copilot'],
            },
            {
                'title': 'Runway Launches Gen-3: AI Video Generation Enters the Hollywood Era',
                'content': 'Runway has unveiled Gen-3, its most advanced AI video generation model. The new system can produce cinema-quality video clips up to 60 seconds long with consistent characters, realistic physics, and professional-grade lighting. Several major film studios have already signed partnerships to integrate Gen-3 into their post-production pipelines.',
                'source': 'Variety',
                'source_url': 'https://variety.com',
                'image_url': 'https://images.unsplash.com/photo-1536240478700-b869070f9279?w=800',
                'published_date': date(2026, 2, 12),
                'tools': ['Runway ML'],
            },
            {
                'title': 'Perplexity AI Partners with Academic Publishers for Research-Grade Citations',
                'content': 'Perplexity AI has announced partnerships with major academic publishers including Springer Nature, Elsevier, and IEEE to provide research-grade citations in its AI-powered search results. The integration allows researchers and students to access peer-reviewed sources directly through Perplexity\'s conversational interface, with proper attribution and links to full papers.',
                'source': 'Nature',
                'source_url': 'https://nature.com',
                'image_url': 'https://images.unsplash.com/photo-1532094349884-543bc11b234d?w=800',
                'published_date': date(2026, 2, 10),
                'tools': ['Perplexity AI'],
            },
            {
                'title': 'AI Tools Market Expected to Reach $200 Billion by 2027',
                'content': 'A new report from Gartner projects the global AI tools market will reach $200 billion by 2027, driven by rapid enterprise adoption of generative AI. The report highlights chatbots, code assistants, and content generation tools as the fastest-growing segments. Companies across all industries are investing heavily in AI integration to improve productivity and reduce costs.',
                'source': 'Forbes',
                'source_url': 'https://forbes.com',
                'image_url': 'https://images.unsplash.com/photo-1551288049-bebda4e38f71?w=800',
                'published_date': date(2026, 2, 8),
                'tools': ['ChatGPT', 'Gemini', 'Claude', 'GitHub Copilot'],
            },
            {
                'title': 'Jasper AI Introduces Multi-Brand Campaign Management for Enterprise',
                'content': 'Jasper AI has launched an enterprise-grade multi-brand campaign management system that allows marketing teams to manage content generation across multiple brands from a single dashboard. The new features include brand voice profiles, automated A/B testing of AI-generated content, and integration with major advertising platforms including Meta, Google Ads, and LinkedIn.',
                'source': 'Marketing Week',
                'source_url': 'https://marketingweek.com',
                'image_url': 'https://images.unsplash.com/photo-1460925895917-afdab827c52f?w=800',
                'published_date': date(2026, 2, 5),
                'tools': ['Jasper AI'],
            },
            {
                'title': 'European Union Passes Comprehensive AI Regulation Framework',
                'content': 'The European Union has officially passed the AI Act, the world\'s most comprehensive regulatory framework for artificial intelligence. The legislation establishes risk-based categories for AI systems, with strict requirements for high-risk applications in healthcare, education, and law enforcement. AI companies have 18 months to comply with the new regulations.',
                'source': 'BBC News',
                'source_url': 'https://bbc.com',
                'image_url': 'https://images.unsplash.com/photo-1529107386315-e1a2ed48a620?w=800',
                'published_date': date(2026, 2, 1),
                'tools': ['ChatGPT', 'Gemini', 'Claude', 'Midjourney'],
            },
            {
                'title': 'DALL·E 3 Now Supports Real-Time Collaborative Image Editing',
                'content': 'OpenAI has added real-time collaborative editing features to DALL·E 3, allowing multiple users to work on the same AI-generated image simultaneously. The update includes layer-based editing, style locking, and version history. Creative teams can now use DALL·E 3 as a collaborative design tool, with changes reflected instantly across all participants\' screens.',
                'source': 'Engadget',
                'source_url': 'https://engadget.com',
                'image_url': 'https://images.unsplash.com/photo-1561070791-2526d30994b5?w=800',
                'published_date': date(2026, 1, 28),
                'tools': ['DALL·E 3', 'ChatGPT'],
            },
        ]

        for data in news_data:
            tool_names = data.pop('tools')
            article, created = NewsArticle.objects.get_or_create(
                title=data['title'],
                defaults=data
            )
            if created:
                for t_name in tool_names:
                    if t_name in tools:
                        article.related_tools.add(tools[t_name])
            status = 'created' if created else 'exists'
            self.stdout.write(f"  Article: {article.title[:50]}... [{status}]")

        self.stdout.write(self.style.SUCCESS(
            f'\n✅ Seeding complete! '
            f'{Category.objects.count()} categories, '
            f'{AITool.objects.count()} tools, '
            f'{NewsArticle.objects.count()} articles.'
        ))
