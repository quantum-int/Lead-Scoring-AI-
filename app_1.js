// Lead Scoring AI Dashboard - JavaScript

class LeadScoringDashboard {
    constructor() {
        this.currentPage = 'dashboard';
        this.leadsData = [];
        this.currentSort = { field: null, direction: 'asc' };
        this.currentPageNumber = 1;
        this.itemsPerPage = 10;
        this.filteredLeads = [];
        this.charts = {};
        
        this.init();
    }

    init() {
        this.generateSampleData();
        this.setupEventListeners();
        this.initializeCharts();
        this.updateDashboard();
        this.setupRealTimeUpdates();
        this.showPage('dashboard');
    }

    generateSampleData() {
        // Base data from provided JSON
        const baseData = [
            {
                "lead_id": "LEAD_000001",
                "company_name": "TechCorp Inc",
                "industry": "Technology",
                "company_size": "201-500",
                "country": "United States",
                "job_title": "VP Marketing", 
                "seniority_level": "VP",
                "lead_source": "LinkedIn",
                "created_date": "2025-09-15",
                "last_activity_date": "2025-09-28",
                "website_visits": 15,
                "page_views": 45,
                "time_on_site_seconds": 1200,
                "content_downloads": 3,
                "email_opens": 8,
                "email_clicks": 5,
                "social_engagement_score": 12,
                "budget_range": "$100K-$500K",
                "is_decision_maker": true,
                "lead_score": 85,
                "lead_grade": "A",
                "conversion_probability": 78.5,
                "revenue": 125000
            },
            {
                "lead_id": "LEAD_000002", 
                "company_name": "HealthPlus Solutions",
                "industry": "Healthcare",
                "company_size": "51-200",
                "country": "Canada",
                "job_title": "Marketing Manager",
                "seniority_level": "Manager", 
                "lead_source": "Google Ads",
                "created_date": "2025-09-12",
                "last_activity_date": "2025-09-25",
                "website_visits": 8,
                "page_views": 22,
                "time_on_site_seconds": 800,
                "content_downloads": 1,
                "email_opens": 5,
                "email_clicks": 2,
                "social_engagement_score": 6,
                "budget_range": "$50K-$100K",
                "is_decision_maker": false,
                "lead_score": 64,
                "lead_grade": "B",
                "conversion_probability": 45.2,
                "revenue": 0
            },
            {
                "lead_id": "LEAD_000003",
                "company_name": "Financial Dynamics",
                "industry": "Financial Services", 
                "company_size": "1000+",
                "country": "United Kingdom",
                "job_title": "CEO",
                "seniority_level": "C-Level",
                "lead_source": "Referral",
                "created_date": "2025-09-20",
                "last_activity_date": "2025-09-30",
                "website_visits": 25,
                "page_views": 80,
                "time_on_site_seconds": 2400,
                "content_downloads": 6,
                "email_opens": 15,
                "email_clicks": 12,
                "social_engagement_score": 20,
                "budget_range": "$500K+",
                "is_decision_maker": true,
                "lead_score": 95,
                "lead_grade": "A",
                "conversion_probability": 92.1,
                "revenue": 450000
            }
        ];

        // Generate additional synthetic data
        const industries = ['Technology', 'Healthcare', 'Financial Services', 'Manufacturing', 'Education', 'Retail', 'Consulting', 'Media', 'Energy', 'Construction'];
        const companySizes = ['1-50', '51-200', '201-500', '501-1000', '1000+'];
        const jobTitles = ['CEO', 'CTO', 'VP Marketing', 'VP Sales', 'Director', 'Manager', 'Marketing Manager', 'Sales Manager', 'IT Director', 'Operations Manager'];
        const seniorityLevels = ['C-Level', 'VP', 'Director', 'Manager', 'Individual'];
        const leadSources = ['LinkedIn', 'Google Ads', 'Referral', 'Website', 'Email Campaign', 'Trade Show', 'Cold Outreach', 'Content Marketing'];
        const countries = ['United States', 'Canada', 'United Kingdom', 'Germany', 'France', 'Australia', 'Japan', 'Singapore'];
        const budgetRanges = ['$10K-$50K', '$50K-$100K', '$100K-$500K', '$500K+'];

        // Start with base data
        this.leadsData = [...baseData];

        // Generate 47 more leads to have 50 total
        for (let i = 4; i <= 50; i++) {
            const leadId = `LEAD_${String(i).padStart(6, '0')}`;
            const industry = industries[Math.floor(Math.random() * industries.length)];
            const companySize = companySizes[Math.floor(Math.random() * companySizes.length)];
            const jobTitle = jobTitles[Math.floor(Math.random() * jobTitles.length)];
            const seniorityLevel = seniorityLevels[Math.floor(Math.random() * seniorityLevels.length)];
            const leadSource = leadSources[Math.floor(Math.random() * leadSources.length)];
            const country = countries[Math.floor(Math.random() * countries.length)];
            const budgetRange = budgetRanges[Math.floor(Math.random() * budgetRanges.length)];
            
            // Generate realistic metrics
            const websiteVisits = Math.floor(Math.random() * 30) + 1;
            const pageViews = websiteVisits * (Math.floor(Math.random() * 5) + 1);
            const contentDownloads = Math.floor(Math.random() * 8);
            const emailOpens = Math.floor(Math.random() * 20);
            const emailClicks = Math.floor(emailOpens * (Math.random() * 0.6));
            const socialEngagement = Math.floor(Math.random() * 25);
            const isDecisionMaker = Math.random() > 0.5;
            
            // Calculate lead score based on various factors
            let leadScore = 0;
            leadScore += websiteVisits * 2;
            leadScore += contentDownloads * 5;
            leadScore += emailClicks * 3;
            leadScore += socialEngagement;
            leadScore += isDecisionMaker ? 20 : 0;
            leadScore += seniorityLevel === 'C-Level' ? 15 : seniorityLevel === 'VP' ? 10 : seniorityLevel === 'Director' ? 5 : 0;
            leadScore += budgetRange === '$500K+' ? 15 : budgetRange === '$100K-$500K' ? 10 : budgetRange === '$50K-$100K' ? 5 : 0;
            
            // Add some randomness
            leadScore += Math.floor(Math.random() * 20) - 10;
            leadScore = Math.max(10, Math.min(100, leadScore));
            
            // Determine grade and probability based on score
            let grade, conversionProbability;
            if (leadScore >= 80) {
                grade = 'A';
                conversionProbability = 70 + Math.random() * 25;
            } else if (leadScore >= 65) {
                grade = 'B';
                conversionProbability = 45 + Math.random() * 25;
            } else if (leadScore >= 45) {
                grade = 'C';
                conversionProbability = 20 + Math.random() * 25;
            } else {
                grade = 'D';
                conversionProbability = 5 + Math.random() * 20;
            }
            
            // Generate revenue (only for converted leads)
            const isConverted = Math.random() < (conversionProbability / 100);
            const revenue = isConverted ? Math.floor(Math.random() * 500000) + 25000 : 0;
            
            // Generate dates
            const createdDaysAgo = Math.floor(Math.random() * 90);
            const createdDate = new Date();
            createdDate.setDate(createdDate.getDate() - createdDaysAgo);
            
            const lastActivityDaysAgo = Math.floor(Math.random() * createdDaysAgo);
            const lastActivityDate = new Date();
            lastActivityDate.setDate(lastActivityDate.getDate() - lastActivityDaysAgo);

            this.leadsData.push({
                lead_id: leadId,
                company_name: this.generateCompanyName(industry),
                industry,
                company_size: companySize,
                country,
                job_title: jobTitle,
                seniority_level: seniorityLevel,
                lead_source: leadSource,
                created_date: createdDate.toISOString().split('T')[0],
                last_activity_date: lastActivityDate.toISOString().split('T')[0],
                website_visits: websiteVisits,
                page_views: pageViews,
                time_on_site_seconds: Math.floor(Math.random() * 3000) + 200,
                content_downloads: contentDownloads,
                email_opens: emailOpens,
                email_clicks: emailClicks,
                social_engagement_score: socialEngagement,
                budget_range: budgetRange,
                is_decision_maker: isDecisionMaker,
                lead_score: leadScore,
                lead_grade: grade,
                conversion_probability: Math.round(conversionProbability * 10) / 10,
                revenue
            });
        }

        // Initialize filteredLeads with all data
        this.filteredLeads = [...this.leadsData];
    }

    generateCompanyName(industry) {
        const prefixes = ['Advanced', 'Global', 'Premier', 'Elite', 'Dynamic', 'Strategic', 'Innovation', 'Future', 'Smart', 'Digital'];
        const suffixes = {
            'Technology': ['Tech', 'Systems', 'Solutions', 'Labs', 'Digital', 'Software', 'AI'],
            'Healthcare': ['Health', 'Medical', 'Care', 'Wellness', 'Pharma', 'Bio'],
            'Financial Services': ['Capital', 'Finance', 'Investments', 'Banking', 'Financial'],
            'Manufacturing': ['Manufacturing', 'Industries', 'Production', 'Corp'],
            'Education': ['Education', 'Learning', 'Academy', 'Institute'],
            'Retail': ['Retail', 'Commerce', 'Shopping', 'Market'],
            'Consulting': ['Consulting', 'Advisory', 'Partners', 'Group'],
            'Media': ['Media', 'Communications', 'Broadcasting', 'Content'],
            'Energy': ['Energy', 'Power', 'Renewables', 'Oil'],
            'Construction': ['Construction', 'Building', 'Development', 'Contractors']
        };
        
        const prefix = prefixes[Math.floor(Math.random() * prefixes.length)];
        const suffix = suffixes[industry][Math.floor(Math.random() * suffixes[industry].length)];
        const endings = ['Inc', 'LLC', 'Corp', 'Ltd', 'Group', 'Solutions', 'Company'];
        const ending = endings[Math.floor(Math.random() * endings.length)];
        
        return `${prefix} ${suffix} ${ending}`;
    }

    setupEventListeners() {
        // Navigation
        document.querySelectorAll('.nav-link').forEach(link => {
            link.addEventListener('click', (e) => {
                const page = e.target.dataset.page;
                this.showPage(page);
            });
        });

        // Search and filters
        document.getElementById('lead-search').addEventListener('input', (e) => {
            this.filterLeads();
        });

        document.getElementById('grade-filter').addEventListener('change', () => {
            this.filterLeads();
        });

        document.getElementById('industry-filter').addEventListener('change', () => {
            this.filterLeads();
        });

        // Export
        document.getElementById('export-leads').addEventListener('click', () => {
            this.exportLeads();
        });

        // Scoring form
        document.getElementById('scoring-form').addEventListener('submit', (e) => {
            e.preventDefault();
            this.calculateLeadScore();
        });

        // Modal
        document.getElementById('close-modal').addEventListener('click', () => {
            this.closeModal();
        });

        document.getElementById('lead-modal').addEventListener('click', (e) => {
            if (e.target.classList.contains('modal-backdrop')) {
                this.closeModal();
            }
        });

        // Table sorting
        document.querySelectorAll('[data-sort]').forEach(header => {
            header.addEventListener('click', (e) => {
                const field = e.target.dataset.sort;
                this.sortLeads(field);
            });
        });
    }

    showPage(pageId) {
        // Update navigation
        document.querySelectorAll('.nav-link').forEach(link => {
            link.classList.remove('active');
        });
        document.querySelector(`[data-page="${pageId}"]`).classList.add('active');

        // Show page
        document.querySelectorAll('.page').forEach(page => {
            page.classList.remove('active');
        });
        document.getElementById(`${pageId}-page`).classList.add('active');

        this.currentPage = pageId;

        // Update page-specific content
        switch(pageId) {
            case 'leads':
                this.populateFilters();
                this.resetFilters(); // Reset filters to show all data
                this.renderLeadsTable();
                break;
            case 'analytics':
                this.initializeAnalyticsCharts();
                break;
            case 'dashboard':
                this.updateDashboard();
                break;
        }
    }

    resetFilters() {
        // Reset search and filter values
        document.getElementById('lead-search').value = '';
        document.getElementById('grade-filter').value = '';
        document.getElementById('industry-filter').value = '';
        
        // Reset filtered data to show all leads
        this.filteredLeads = [...this.leadsData];
        this.currentPageNumber = 1;
    }

    updateDashboard() {
        // Update KPIs
        const totalLeads = this.leadsData.length;
        const convertedLeads = this.leadsData.filter(lead => lead.revenue > 0).length;
        const conversionRate = ((convertedLeads / totalLeads) * 100).toFixed(1);
        const avgScore = Math.round(this.leadsData.reduce((sum, lead) => sum + lead.lead_score, 0) / totalLeads);
        const totalRevenue = this.leadsData.reduce((sum, lead) => sum + lead.revenue, 0);

        document.getElementById('total-leads').textContent = totalLeads;
        document.getElementById('conversion-rate').textContent = `${conversionRate}%`;
        document.getElementById('avg-score').textContent = avgScore;
        document.getElementById('total-revenue').textContent = `$${(totalRevenue / 1000).toFixed(0)}K`;

        // Update activity feed
        this.updateActivityFeed();
    }

    updateActivityFeed() {
        const feed = document.getElementById('activity-feed');
        const recentLeads = this.leadsData
            .sort((a, b) => new Date(b.last_activity_date) - new Date(a.last_activity_date))
            .slice(0, 6);

        feed.innerHTML = recentLeads.map(lead => `
            <div class="activity-item">
                <div class="activity-icon grade-${lead.lead_grade.toLowerCase()}">
                    ${lead.lead_grade}
                </div>
                <div class="activity-content">
                    <h4>${lead.company_name}</h4>
                    <p>Score: ${lead.lead_score} • ${lead.industry}</p>
                </div>
                <div class="activity-time">
                    ${this.formatDate(lead.last_activity_date)}
                </div>
            </div>
        `).join('');
    }

    initializeCharts() {
        this.renderGradeChart();
        this.renderScoreChart();
        this.renderIndustryChart();
        this.renderSourceChart();
    }

    renderGradeChart() {
        const ctx = document.getElementById('gradeChart').getContext('2d');
        const gradeData = this.leadsData.reduce((acc, lead) => {
            acc[lead.lead_grade] = (acc[lead.lead_grade] || 0) + 1;
            return acc;
        }, {});

        this.charts.gradeChart = new Chart(ctx, {
            type: 'doughnut',
            data: {
                labels: Object.keys(gradeData),
                datasets: [{
                    data: Object.values(gradeData),
                    backgroundColor: ['#1FB8CD', '#FFC185', '#B4413C', '#5D878F'],
                    borderWidth: 0
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: {
                    legend: {
                        position: 'bottom'
                    }
                }
            }
        });
    }

    renderScoreChart() {
        const ctx = document.getElementById('scoreChart').getContext('2d');
        const scoreRanges = { '0-25': 0, '26-50': 0, '51-75': 0, '76-100': 0 };
        
        this.leadsData.forEach(lead => {
            if (lead.lead_score <= 25) scoreRanges['0-25']++;
            else if (lead.lead_score <= 50) scoreRanges['26-50']++;
            else if (lead.lead_score <= 75) scoreRanges['51-75']++;
            else scoreRanges['76-100']++;
        });

        this.charts.scoreChart = new Chart(ctx, {
            type: 'bar',
            data: {
                labels: Object.keys(scoreRanges),
                datasets: [{
                    label: 'Number of Leads',
                    data: Object.values(scoreRanges),
                    backgroundColor: '#1FB8CD',
                    borderRadius: 4
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: {
                    legend: {
                        display: false
                    }
                },
                scales: {
                    y: {
                        beginAtZero: true
                    }
                }
            }
        });
    }

    renderIndustryChart() {
        const ctx = document.getElementById('industryChart').getContext('2d');
        const industryData = this.leadsData.reduce((acc, lead) => {
            acc[lead.industry] = (acc[lead.industry] || 0) + 1;
            return acc;
        }, {});

        const topIndustries = Object.entries(industryData)
            .sort(([,a], [,b]) => b - a)
            .slice(0, 8);

        this.charts.industryChart = new Chart(ctx, {
            type: 'bar',
            data: {
                labels: topIndustries.map(([industry]) => industry),
                datasets: [{
                    label: 'Leads Count',
                    data: topIndustries.map(([, count]) => count),
                    backgroundColor: '#FFC185',
                    borderRadius: 4
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                indexAxis: 'y',
                plugins: {
                    legend: {
                        display: false
                    }
                },
                scales: {
                    x: {
                        beginAtZero: true
                    }
                }
            }
        });
    }

    renderSourceChart() {
        const ctx = document.getElementById('sourceChart').getContext('2d');
        const sourceData = this.leadsData.reduce((acc, lead) => {
            acc[lead.lead_source] = (acc[lead.lead_source] || 0) + 1;
            return acc;
        }, {});

        this.charts.sourceChart = new Chart(ctx, {
            type: 'pie',
            data: {
                labels: Object.keys(sourceData),
                datasets: [{
                    data: Object.values(sourceData),
                    backgroundColor: ['#1FB8CD', '#FFC185', '#B4413C', '#ECEBD5', '#5D878F', '#DB4545', '#D2BA4C', '#964325'],
                    borderWidth: 0
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: {
                    legend: {
                        position: 'bottom'
                    }
                }
            }
        });
    }

    populateFilters() {
        // Populate industry filter
        const industries = [...new Set(this.leadsData.map(lead => lead.industry))].sort();
        const industryFilter = document.getElementById('industry-filter');
        industryFilter.innerHTML = '<option value="">All Industries</option>' +
            industries.map(industry => `<option value="${industry}">${industry}</option>`).join('');
    }

    filterLeads() {
        const searchTerm = document.getElementById('lead-search').value.toLowerCase();
        const gradeFilter = document.getElementById('grade-filter').value;
        const industryFilter = document.getElementById('industry-filter').value;

        this.filteredLeads = this.leadsData.filter(lead => {
            const matchesSearch = !searchTerm || 
                lead.company_name.toLowerCase().includes(searchTerm) ||
                lead.industry.toLowerCase().includes(searchTerm) ||
                lead.lead_id.toLowerCase().includes(searchTerm);
            
            const matchesGrade = !gradeFilter || lead.lead_grade === gradeFilter;
            const matchesIndustry = !industryFilter || lead.industry === industryFilter;

            return matchesSearch && matchesGrade && matchesIndustry;
        });

        this.currentPageNumber = 1;
        this.renderLeadsTable();
    }

    sortLeads(field) {
        if (this.currentSort.field === field) {
            this.currentSort.direction = this.currentSort.direction === 'asc' ? 'desc' : 'asc';
        } else {
            this.currentSort.field = field;
            this.currentSort.direction = 'asc';
        }

        this.filteredLeads.sort((a, b) => {
            let aVal = a[field];
            let bVal = b[field];
            
            if (typeof aVal === 'string') {
                aVal = aVal.toLowerCase();
                bVal = bVal.toLowerCase();
            }
            
            if (this.currentSort.direction === 'asc') {
                return aVal > bVal ? 1 : -1;
            } else {
                return aVal < bVal ? 1 : -1;
            }
        });

        this.renderLeadsTable();
    }

    renderLeadsTable() {
        const start = (this.currentPageNumber - 1) * this.itemsPerPage;
        const end = start + this.itemsPerPage;
        const pageLeads = this.filteredLeads.slice(start, end);

        const tbody = document.getElementById('leads-table-body');
        tbody.innerHTML = pageLeads.map(lead => `
            <tr>
                <td>${lead.lead_id}</td>
                <td>${lead.company_name}</td>
                <td>${lead.industry}</td>
                <td>${lead.lead_score}</td>
                <td><span class="grade-badge grade-${lead.lead_grade.toLowerCase()}">${lead.lead_grade}</span></td>
                <td>${lead.conversion_probability}%</td>
                <td><button class="action-btn" onclick="dashboard.showLeadDetails('${lead.lead_id}')">View</button></td>
            </tr>
        `).join('');

        this.renderPagination();
    }

    renderPagination() {
        const totalPages = Math.ceil(this.filteredLeads.length / this.itemsPerPage);
        const pagination = document.getElementById('pagination');
        
        let paginationHTML = '';
        
        if (this.currentPageNumber > 1) {
            paginationHTML += `<button class="page-btn" onclick="dashboard.goToPage(${this.currentPageNumber - 1})">Previous</button>`;
        }
        
        for (let i = Math.max(1, this.currentPageNumber - 2); i <= Math.min(totalPages, this.currentPageNumber + 2); i++) {
            paginationHTML += `<button class="page-btn ${i === this.currentPageNumber ? 'active' : ''}" onclick="dashboard.goToPage(${i})">${i}</button>`;
        }
        
        if (this.currentPageNumber < totalPages) {
            paginationHTML += `<button class="page-btn" onclick="dashboard.goToPage(${this.currentPageNumber + 1})">Next</button>`;
        }
        
        pagination.innerHTML = paginationHTML;
    }

    goToPage(page) {
        this.currentPageNumber = page;
        this.renderLeadsTable();
    }

    showLeadDetails(leadId) {
        const lead = this.leadsData.find(l => l.lead_id === leadId);
        if (!lead) return;

        const modalBody = document.getElementById('modal-body');
        modalBody.innerHTML = `
            <div class="modal-detail-grid">
                <div class="detail-item">
                    <div class="detail-label">Lead ID</div>
                    <div class="detail-value">${lead.lead_id}</div>
                </div>
                <div class="detail-item">
                    <div class="detail-label">Company</div>
                    <div class="detail-value">${lead.company_name}</div>
                </div>
                <div class="detail-item">
                    <div class="detail-label">Industry</div>
                    <div class="detail-value">${lead.industry}</div>
                </div>
                <div class="detail-item">
                    <div class="detail-label">Company Size</div>
                    <div class="detail-value">${lead.company_size}</div>
                </div>
                <div class="detail-item">
                    <div class="detail-label">Job Title</div>
                    <div class="detail-value">${lead.job_title}</div>
                </div>
                <div class="detail-item">
                    <div class="detail-label">Seniority</div>
                    <div class="detail-value">${lead.seniority_level}</div>
                </div>
                <div class="detail-item">
                    <div class="detail-label">Lead Source</div>
                    <div class="detail-value">${lead.lead_source}</div>
                </div>
                <div class="detail-item">
                    <div class="detail-label">Created Date</div>
                    <div class="detail-value">${this.formatDate(lead.created_date)}</div>
                </div>
                <div class="detail-item">
                    <div class="detail-label">Website Visits</div>
                    <div class="detail-value">${lead.website_visits}</div>
                </div>
                <div class="detail-item">
                    <div class="detail-label">Content Downloads</div>
                    <div class="detail-value">${lead.content_downloads}</div>
                </div>
                <div class="detail-item">
                    <div class="detail-label">Email Opens</div>
                    <div class="detail-value">${lead.email_opens}</div>
                </div>
                <div class="detail-item">
                    <div class="detail-label">Budget Range</div>
                    <div class="detail-value">${lead.budget_range}</div>
                </div>
                <div class="detail-item">
                    <div class="detail-label">Lead Score</div>
                    <div class="detail-value">${lead.lead_score}</div>
                </div>
                <div class="detail-item">
                    <div class="detail-label">Grade</div>
                    <div class="detail-value"><span class="grade-badge grade-${lead.lead_grade.toLowerCase()}">${lead.lead_grade}</span></div>
                </div>
                <div class="detail-item">
                    <div class="detail-label">Conversion Probability</div>
                    <div class="detail-value">${lead.conversion_probability}%</div>
                </div>
                <div class="detail-item">
                    <div class="detail-label">Revenue</div>
                    <div class="detail-value">$${lead.revenue.toLocaleString()}</div>
                </div>
            </div>
        `;

        document.getElementById('lead-modal').classList.remove('hidden');
    }

    closeModal() {
        document.getElementById('lead-modal').classList.add('hidden');
    }

    calculateLeadScore() {
        const form = document.getElementById('scoring-form');
        const formData = new FormData(form);
        const data = Object.fromEntries(formData.entries());

        // Show loading
        document.getElementById('loading').classList.remove('hidden');

        // Simulate AI calculation delay
        setTimeout(() => {
            // Calculate score based on form data
            let score = 0;
            
            // Industry scoring
            const industryScores = {
                'Technology': 15,
                'Financial Services': 12,
                'Healthcare': 10,
                'Manufacturing': 8,
                'Education': 6,
                'Retail': 5
            };
            score += industryScores[data.industry] || 5;

            // Company size scoring
            const sizeScores = {
                '1000+': 20,
                '501-1000': 15,
                '201-500': 12,
                '51-200': 8,
                '1-50': 5
            };
            score += sizeScores[data.company_size] || 5;

            // Seniority scoring
            const seniorityScores = {
                'C-Level': 20,
                'VP': 15,
                'Director': 10,
                'Manager': 8,
                'Individual': 3
            };
            score += seniorityScores[data.seniority_level] || 3;

            // Lead source scoring
            const sourceScores = {
                'Referral': 15,
                'LinkedIn': 12,
                'Website': 10,
                'Google Ads': 8,
                'Email Campaign': 6,
                'Trade Show': 5
            };
            score += sourceScores[data.lead_source] || 5;

            // Budget scoring
            const budgetScores = {
                '$500K+': 20,
                '$100K-$500K': 15,
                '$50K-$100K': 10,
                '$10K-$50K': 5
            };
            score += budgetScores[data.budget_range] || 5;

            // Activity scoring
            score += parseInt(data.website_visits || 0) * 1;
            score += parseInt(data.content_downloads || 0) * 3;
            score += parseInt(data.email_opens || 0) * 2;

            // Decision maker bonus
            if (data.is_decision_maker === 'true') {
                score += 15;
            }

            // Cap score at 100
            score = Math.min(100, Math.max(10, score));

            // Determine grade and probability
            let grade, probability;
            if (score >= 80) {
                grade = 'A';
                probability = 70 + (score - 80) * 1.2;
            } else if (score >= 65) {
                grade = 'B';
                probability = 45 + (score - 65) * 1.7;
            } else if (score >= 45) {
                grade = 'C';
                probability = 20 + (score - 45) * 1.2;
            } else {
                grade = 'D';
                probability = 5 + score * 0.3;
            }

            probability = Math.min(95, Math.max(5, probability));

            // Update UI
            document.getElementById('predicted-score').textContent = Math.round(score);
            document.getElementById('predicted-grade').textContent = grade;
            document.getElementById('predicted-probability').textContent = `${probability.toFixed(1)}%`;

            // Generate recommendation
            let recommendation = '';
            if (score >= 80) {
                recommendation = `<h4>🎯 High Priority Lead</h4><p>This lead shows excellent potential with a score of ${Math.round(score)}. Immediate follow-up recommended with personalized outreach. Consider direct sales contact within 24 hours.</p>`;
            } else if (score >= 65) {
                recommendation = `<h4>⚡ Good Prospect</h4><p>This is a promising lead with a score of ${Math.round(score)}. Schedule a follow-up call and send targeted content. Monitor engagement closely.</p>`;
            } else if (score >= 45) {
                recommendation = `<h4>📈 Nurture Required</h4><p>This lead needs nurturing with a score of ${Math.round(score)}. Add to email campaigns and provide valuable content to increase engagement.</p>`;
            } else {
                recommendation = `<h4>⏳ Long-term Prospect</h4><p>This lead requires significant nurturing with a score of ${Math.round(score)}. Focus on educational content and building relationship over time.</p>`;
            }

            document.getElementById('recommendation').innerHTML = recommendation;

            // Show results
            document.getElementById('scoring-placeholder').classList.add('hidden');
            document.getElementById('scoring-results').classList.remove('hidden');

            // Hide loading
            document.getElementById('loading').classList.add('hidden');

        }, 1500);
    }

    initializeAnalyticsCharts() {
        this.renderFunnelChart();
        this.renderScatterChart();
        this.renderTrendsChart();
    }

    renderFunnelChart() {
        const ctx = document.getElementById('funnelChart');
        if (!ctx) return;

        const funnelData = [
            { stage: 'Visitors', count: this.leadsData.length * 5 },
            { stage: 'Leads', count: this.leadsData.length },
            { stage: 'Qualified', count: this.leadsData.filter(l => l.lead_score >= 65).length },
            { stage: 'Converted', count: this.leadsData.filter(l => l.revenue > 0).length }
        ];

        new Chart(ctx, {
            type: 'bar',
            data: {
                labels: funnelData.map(d => d.stage),
                datasets: [{
                    label: 'Count',
                    data: funnelData.map(d => d.count),
                    backgroundColor: ['#1FB8CD', '#FFC185', '#B4413C', '#5D878F'],
                    borderRadius: 4
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                indexAxis: 'y',
                plugins: {
                    legend: { display: false }
                }
            }
        });
    }

    renderScatterChart() {
        const ctx = document.getElementById('scatterChart');
        if (!ctx) return;

        const gradeColors = {
            'A': '#1FB8CD',
            'B': '#FFC185', 
            'C': '#B4413C',
            'D': '#5D878F'
        };

        const datasets = Object.keys(gradeColors).map(grade => ({
            label: `Grade ${grade}`,
            data: this.leadsData.filter(l => l.lead_grade === grade).map(lead => ({
                x: lead.lead_score,
                y: lead.conversion_probability
            })),
            backgroundColor: gradeColors[grade],
            borderColor: gradeColors[grade]
        }));

        new Chart(ctx, {
            type: 'scatter',
            data: { datasets },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                scales: {
                    x: { title: { display: true, text: 'Lead Score' } },
                    y: { title: { display: true, text: 'Conversion Probability (%)' } }
                }
            }
        });
    }

    renderTrendsChart() {
        const ctx = document.getElementById('trendsChart');
        if (!ctx) return;

        // Generate monthly data
        const months = ['Aug', 'Sep', 'Oct', 'Nov', 'Dec'];
        const leadCounts = [28, 35, 42, 38, 45];
        const conversionRates = [18, 22, 28, 25, 31];

        new Chart(ctx, {
            type: 'line',
            data: {
                labels: months,
                datasets: [{
                    label: 'New Leads',
                    data: leadCounts,
                    borderColor: '#1FB8CD',
                    backgroundColor: '#1FB8CD',
                    yAxisID: 'y'
                }, {
                    label: 'Conversion Rate (%)',
                    data: conversionRates,
                    borderColor: '#FFC185',
                    backgroundColor: '#FFC185',
                    yAxisID: 'y1'
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                scales: {
                    y: { type: 'linear', display: true, position: 'left' },
                    y1: { type: 'linear', display: true, position: 'right', grid: { drawOnChartArea: false } }
                }
            }
        });
    }

    exportLeads() {
        const csv = this.convertToCSV(this.filteredLeads);
        const blob = new Blob([csv], { type: 'text/csv' });
        const url = window.URL.createObjectURL(blob);
        const a = document.createElement('a');
        a.style.display = 'none';
        a.href = url;
        a.download = 'leads_export.csv';
        document.body.appendChild(a);
        a.click();
        window.URL.revokeObjectURL(url);
        document.body.removeChild(a);
    }

    convertToCSV(data) {
        const headers = Object.keys(data[0]).join(',');
        const rows = data.map(obj => Object.values(obj).join(','));
        return headers + '\n' + rows.join('\n');
    }

    setupRealTimeUpdates() {
        // Simulate real-time updates every 30 seconds
        setInterval(() => {
            // Randomly update some lead scores and metrics
            const randomLead = this.leadsData[Math.floor(Math.random() * this.leadsData.length)];
            const change = Math.floor(Math.random() * 10) - 5; // -5 to +5
            randomLead.lead_score = Math.max(10, Math.min(100, randomLead.lead_score + change));
            
            // Update grade based on new score
            if (randomLead.lead_score >= 80) randomLead.lead_grade = 'A';
            else if (randomLead.lead_score >= 65) randomLead.lead_grade = 'B';
            else if (randomLead.lead_score >= 45) randomLead.lead_grade = 'C';
            else randomLead.lead_grade = 'D';

            // Update UI if on dashboard
            if (this.currentPage === 'dashboard') {
                this.updateDashboard();
            } else if (this.currentPage === 'leads') {
                this.renderLeadsTable();
            }
        }, 30000);
    }

    formatDate(dateString) {
        return new Date(dateString).toLocaleDateString('en-US', {
            month: 'short',
            day: 'numeric'
        });
    }
}

// Initialize the dashboard when DOM is loaded
document.addEventListener('DOMContentLoaded', () => {
    window.dashboard = new LeadScoringDashboard();
});