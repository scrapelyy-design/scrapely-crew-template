# Scrape.ly Web Data & Lead Generation Crew

An enterprise-ready [CrewAI](https://crewai.com) multi-agent template powered by **Scrape.ly** (by TeraShift GmbH). It automates public web scraping, local business lead generation, social media research, and structured data extraction using Scrape.ly's 580+ ready-made scrapers and RAG Web Browser—with built-in residential proxies and zero infrastructure maintenance.

## Description
Manual web scraping and proxy management slow down research, lead generation, and data enrichment pipelines. This crew template pairs CrewAI agents with [Scrape.ly](https://scrape.ly/) (`https://api.scrape.ly` and `https://mcp.scrape.ly`) so teams can discover scrapers, collect clean web data, and turn raw outputs into structured JSON, CSV, or markdown reports.

## Example Use Cases
- **Local Business Lead Generation:** Extract business names, addresses, phone numbers, websites, and ratings using Scrape.ly's Google Maps Scraper.
- **Social & Creator Research:** Gather public profiles, follower counts, posts, and engagement data from platforms like Instagram and TikTok.
- **E-Commerce & Market Monitoring:** Track product listings, pricing, and availability across marketplaces like Amazon.
- **AI & RAG Web Research:** Pull clean, LLM-ready web content using Scrape.ly's RAG Web Browser Actor for research agents.

## Dependencies & Prerequisites
- Python `>=3.10 <3.13`
- [CrewAI](https://crewai.com) and [UV](https://docs.astral.sh/uv/)
- A **Scrape.ly** account and API key from [scrape.ly](https://scrape.ly/) (includes free tier credit to get started)
- An LLM API key (such as OpenAI or another CrewAI-supported model provider)

## Configuration Instructions
1. Clone or fork this repository and open the project directory.
2. Create a `.env` file in the project root with your credentials:

```env
SCRAPELY_API_KEY=your_scrapely_api_key
OPENAI_API_KEY=your_llm_api_key
