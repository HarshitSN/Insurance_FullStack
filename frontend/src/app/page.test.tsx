import { render, screen } from '@testing-library/react';
import Home from './page';

// Mock next/image
jest.mock('next/image', () => ({
  __esModule: true,
  default: (props: any) => {
    // eslint-disable-next-line @next/next/no-img-element, jsx-a11y/alt-text
    return <img {...props} />;
  },
}));

describe('Home Component', () => {
  describe('Component Rendering', () => {
    it('should render the main container div', () => {
      const { container } = render(<Home />);
      const mainContainer = container.querySelector('.flex.flex-col.flex-1');
      expect(mainContainer).toBeInTheDocument();
    });

    it('should render the main element', () => {
      render(<Home />);
      const mainElement = document.querySelector('main');
      expect(mainElement).toBeInTheDocument();
    });

    it('should apply correct classes to main container div', () => {
      const { container } = render(<Home />);
      const mainContainer = container.querySelector('div');
      expect(mainContainer).toHaveClass('flex');
      expect(mainContainer).toHaveClass('flex-col');
      expect(mainContainer).toHaveClass('flex-1');
      expect(mainContainer).toHaveClass('items-center');
      expect(mainContainer).toHaveClass('justify-center');
      expect(mainContainer).toHaveClass('bg-zinc-50');
      expect(mainContainer).toHaveClass('font-sans');
      expect(mainContainer).toHaveClass('dark:bg-black');
    });

    it('should apply correct classes to main element', () => {
      const { container } = render(<Home />);
      const mainElement = container.querySelector('main');
      expect(mainElement).toHaveClass('flex');
      expect(mainElement).toHaveClass('flex-1');
      expect(mainElement).toHaveClass('w-full');
      expect(mainElement).toHaveClass('max-w-3xl');
      expect(mainElement).toHaveClass('flex-col');
      expect(mainElement).toHaveClass('items-center');
      expect(mainElement).toHaveClass('justify-between');
    });
  });

  describe('Next.js Logo Image', () => {
    it('should render the Next.js logo image', () => {
      render(<Home />);
      const nextLogo = screen.getByAltText('Next.js logo');
      expect(nextLogo).toBeInTheDocument();
    });

    it('should have correct src attribute for Next.js logo', () => {
      render(<Home />);
      const nextLogo = screen.getByAltText('Next.js logo');
      expect(nextLogo).toHaveAttribute('src', '/next.svg');
    });

    it('should have correct dimensions for Next.js logo', () => {
      render(<Home />);
      const nextLogo = screen.getByAltText('Next.js logo');
      expect(nextLogo).toHaveAttribute('width', '100');
      expect(nextLogo).toHaveAttribute('height', '20');
    });

    it('should have priority attribute for Next.js logo', () => {
      render(<Home />);
      const nextLogo = screen.getByAltText('Next.js logo');
      expect(nextLogo).toHaveAttribute('priority');
    });

    it('should have dark:invert class for Next.js logo', () => {
      render(<Home />);
      const nextLogo = screen.getByAltText('Next.js logo');
      expect(nextLogo).toHaveClass('dark:invert');
    });
  });

  describe('Main Heading', () => {
    it('should render the main heading text', () => {
      render(<Home />);
      expect(screen.getByText('To get started, edit the page.tsx file.')).toBeInTheDocument();
    });

    it('should render heading as h1 element', () => {
      render(<Home />);
      const heading = screen.getByRole('heading', { level: 1 });
      expect(heading).toBeInTheDocument();
      expect(heading).toHaveTextContent('To get started, edit the page.tsx file.');
    });

    it('should apply correct classes to heading', () => {
      render(<Home />);
      const heading = screen.getByRole('heading', { level: 1 });
      expect(heading).toHaveClass('max-w-xs');
      expect(heading).toHaveClass('text-3xl');
      expect(heading).toHaveClass('font-semibold');
      expect(heading).toHaveClass('leading-10');
      expect(heading).toHaveClass('tracking-tight');
      expect(heading).toHaveClass('text-black');
      expect(heading).toHaveClass('dark:text-zinc-50');
    });
  });

  describe('Description Paragraph', () => {
    it('should render the description paragraph', () => {
      render(<Home />);
      const paragraph = screen.getByText(/Looking for a starting point or more instructions\?/);
      expect(paragraph).toBeInTheDocument();
    });

    it('should apply correct classes to description paragraph', () => {
      render(<Home />);
      const paragraph = screen.getByText(/Looking for a starting point or more instructions\?/);
      expect(paragraph).toHaveClass('max-w-md');
      expect(paragraph).toHaveClass('text-lg');
      expect(paragraph).toHaveClass('leading-8');
      expect(paragraph).toHaveClass('text-zinc-600');
      expect(paragraph).toHaveClass('dark:text-zinc-400');
    });

    it('should contain Templates link text', () => {
      render(<Home />);
      expect(screen.getByText('Templates')).toBeInTheDocument();
    });

    it('should contain Learning link text', () => {
      render(<Home />);
      expect(screen.getByText('Learning')).toBeInTheDocument();
    });
  });

  describe('Templates Link', () => {
    it('should render Templates link with correct href', () => {
      render(<Home />);
      const templatesLink = screen.getByRole('link', { name: 'Templates' });
      expect(templatesLink).toBeInTheDocument();
      expect(templatesLink).toHaveAttribute(
        'href',
        'https://vercel.com/templates?framework=next.js&utm_source=create-next-app&utm_medium=appdir-template-tw&utm_campaign=create-next-app'
      );
    });

    it('should apply correct classes to Templates link', () => {
      render(<Home />);
      const templatesLink = screen.getByRole('link', { name: 'Templates' });
      expect(templatesLink).toHaveClass('font-medium');
      expect(templatesLink).toHaveClass('text-zinc-950');
      expect(templatesLink).toHaveClass('dark:text-zinc-50');
    });
  });

  describe('Learning Link', () => {
    it('should render Learning link with correct href', () => {
      render(<Home />);
      const learningLink = screen.getByRole('link', { name: 'Learning' });
      expect(learningLink).toBeInTheDocument();
      expect(learningLink).toHaveAttribute(
        'href',
        'https://nextjs.org/learn?utm_source=create-next-app&utm_medium=appdir-template-tw&utm_campaign=create-next-app'
      );
    });

    it('should apply correct classes to Learning link', () => {
      render(<Home />);
      const learningLink = screen.getByRole('link', { name: 'Learning' });
      expect(learningLink).toHaveClass('font-medium');
      expect(learningLink).toHaveClass('text-zinc-950');
      expect(learningLink).toHaveClass('dark:text-zinc-50');
    });
  });

  describe('Vercel Logo Image', () => {
    it('should render the Vercel logo image', () => {
      render(<Home />);
      const vercelLogo = screen.getByAltText('Vercel logomark');
      expect(vercelLogo).toBeInTheDocument();
    });

    it('should have correct src attribute for Vercel logo', () => {
      render(<Home />);
      const vercelLogo = screen.getByAltText('Vercel logomark');
      expect(vercelLogo).toHaveAttribute('src', '/vercel.svg');
    });

    it('should have correct dimensions for Vercel logo', () => {
      render(<Home />);
      const vercelLogo = screen.getByAltText('Vercel logomark');
      expect(vercelLogo).toHaveAttribute('width', '16');
      expect(vercelLogo).toHaveAttribute('height', '16');
    });

    it('should have dark:invert class for Vercel logo', () => {
      render(<Home />);
      const vercelLogo = screen.getByAltText('Vercel logomark');
      expect(vercelLogo).toHaveClass('dark:invert');
    });
  });

  describe('Deploy Now Button/Link', () => {
    it('should render Deploy Now link', () => {
      render(<Home />);
      const deployLink = screen.getByRole('link', { name: /Deploy Now/i });
      expect(deployLink).toBeInTheDocument();
    });

    it('should have correct href for Deploy Now link', () => {
      render(<Home />);
      const deployLink = screen.getByRole('link', { name: /Deploy Now/i });
      expect(deployLink).toHaveAttribute(
        'href',
        'https://vercel.com/new?utm_source=create-next-app&utm_medium=appdir-template-tw&utm_campaign=create-next-app'
      );
    });

    it('should have target="_blank" for Deploy Now link', () => {
      render(<Home />);
      const deployLink = screen.getByRole('link', { name: /Deploy Now/i });
      expect(deployLink).toHaveAttribute('target', '_blank');
    });

    it('should have rel="noopener noreferrer" for Deploy Now link', () => {
      render(<Home />);
      const deployLink = screen.getByRole('link', { name: /Deploy Now/i });
      expect(deployLink).toHaveAttribute('rel', 'noopener noreferrer');
    });

    it('should apply correct classes to Deploy Now link', () => {
      render(<Home />);
      const deployLink = screen.getByRole('link', { name: /Deploy Now/i });
      expect(deployLink).toHaveClass('flex');
      expect(deployLink).toHaveClass('h-12');
      expect(deployLink).toHaveClass('w-full');
      expect(deployLink).toHaveClass('items-center');
      expect(deployLink).toHaveClass('justify-center');
      expect(deployLink).toHaveClass('gap-2');
      expect(deployLink).toHaveClass('rounded-full');
      expect(deployLink).toHaveClass('bg-foreground');
      expect(deployLink).toHaveClass('px-5');
      expect(deployLink).toHaveClass('text-background');
    });
  });

  describe('Documentation Link', () => {
    it('should render Documentation link', () => {
      render(<Home />);
      const docLink = screen.getByRole('link', { name: 'Documentation' });
      expect(docLink).toBeInTheDocument();
    });

    it('should have correct href for Documentation link', () => {
      render(<Home />);
      const docLink = screen.getByRole('link', { name: 'Documentation' });
      expect(docLink).toHaveAttribute(
        'href',
        'https://nextjs.org/docs?utm_source=create-next-app&utm_medium=appdir-template-tw&utm_campaign=create-next-app'
      );
    });

    it('should have target="_blank" for Documentation link', () => {
      render(<Home />);
      const docLink = screen.getByRole('link', { name: 'Documentation' });
      expect(docLink).toHaveAttribute('target', '_blank');
    });

    it('should have rel="noopener noreferrer" for Documentation link', () => {
      render(<Home />);
      const docLink = screen.getByRole('link', { name: 'Documentation' });
      expect(docLink).toHaveAttribute('rel', 'noopener noreferrer');
    });

    it('should apply correct classes to Documentation link', () => {
      render(<Home />);
      const docLink = screen.getByRole('link', { name: 'Documentation' });
      expect(docLink).toHaveClass('flex');
      expect(docLink).toHaveClass('h-12');
      expect(docLink).toHaveClass('w-full');
      expect(docLink).toHaveClass('items-center');
      expect(docLink).toHaveClass('justify-center');
      expect(docLink).toHaveClass('rounded-full');
      expect(docLink).toHaveClass('border');
      expect(docLink).toHaveClass('border-solid');
    });
  });

  describe('Link Count and Structure', () => {
    // Boundary: exact count of links
    it('should render exactly 4 anchor links', () => {
      render(<Home />);
      const links = screen.getAllByRole('link');
      expect(links).toHaveLength(4);
    });

    it('should have all external links with security attributes', () => {
      render(<Home />);
      const externalLinks = screen.getAllByRole('link').filter(
        link => link.getAttribute('target') === '_blank'
      );
      // Deploy Now and Documentation links should have target="_blank"
      expect(externalLinks).toHaveLength(2);

      externalLinks.forEach(link => {
        expect(link).toHaveAttribute('rel', 'noopener noreferrer');
      });
    });
  });

  describe('Image Count', () => {
    // Boundary: exact count of images
    it('should render exactly 2 images', () => {
      render(<Home />);
      const images = screen.getAllByRole('img');
      expect(images).toHaveLength(2);
    });

    it('should have all images with alt text', () => {
      render(<Home />);
      const images = screen.getAllByRole('img');
      images.forEach(img => {
        expect(img).toHaveAttribute('alt');
        expect(img.getAttribute('alt')).not.toBe('');
      });
    });
  });

  describe('Content Container Structure', () => {
    it('should render content wrapper with flex and gap classes', () => {
      const { container } = render(<Home />);
      const contentDiv = container.querySelector('.flex.flex-col.items-center.gap-6');
      expect(contentDiv).toBeInTheDocument();
    });

    it('should render button container with correct classes', () => {
      const { container } = render(<Home />);
      const buttonContainer = container.querySelector('.flex.flex-col.gap-4');
      expect(buttonContainer).toBeInTheDocument();
    });
  });

  describe('Responsive Classes', () => {
    it('should have responsive classes on main element', () => {
      const { container } = render(<Home />);
      const mainElement = container.querySelector('main');
      expect(mainElement?.className).toContain('sm:items-start');
    });

    it('should have responsive classes on content div', () => {
      const { container } = render(<Home />);
      const contentDiv = container.querySelector('.text-center');
      expect(contentDiv).toBeInTheDocument();
      expect(contentDiv?.className).toContain('sm:text-left');
      expect(contentDiv?.className).toContain('sm:items-start');
    });

    it('should have responsive classes on button container', () => {
      const { container } = render(<Home />);
      const buttonContainer = container.querySelector('.flex.flex-col.gap-4');
      expect(buttonContainer?.className).toContain('sm:flex-row');
    });

    it('should have responsive width classes on buttons', () => {
      const { container } = render(<Home />);
      const deployButton = screen.getByRole('link', { name: /Deploy Now/i });
      expect(deployButton.className).toContain('md:w-[158px]');
    });
  });

  describe('Text Content Verification', () => {
    // Equivalence Class: verify all text content is present
    it('should contain all expected text content', () => {
      render(<Home />);

      expect(screen.getByText('To get started, edit the page.tsx file.')).toBeInTheDocument();
      expect(screen.getByText(/Looking for a starting point or more instructions\?/)).toBeInTheDocument();
      expect(screen.getByText('Templates')).toBeInTheDocument();
      expect(screen.getByText('Learning')).toBeInTheDocument();
      expect(screen.getByText('Deploy Now')).toBeInTheDocument();
      expect(screen.getByText('Documentation')).toBeInTheDocument();
    });

    it('should have text content in correct order', () => {
      const { container } = render(<Home />);
      const text = container.textContent || '';

      const headingIndex = text.indexOf('To get started');
      const templatesIndex = text.indexOf('Templates');
      const learningIndex = text.indexOf('Learning');
      const deployIndex = text.indexOf('Deploy Now');
      const docsIndex = text.indexOf('Documentation');

      expect(headingIndex).toBeLessThan(templatesIndex);
      expect(templatesIndex).toBeLessThan(learningIndex);
      expect(learningIndex).toBeLessThan(deployIndex);
      expect(deployIndex).toBeLessThan(docsIndex);
    });
  });

  describe('Layout and Spacing', () => {
    it('should have padding classes on main element', () => {
      const { container } = render(<Home />);
      const mainElement = container.querySelector('main');
      expect(mainElement?.className).toContain('py-32');
      expect(mainElement?.className).toContain('px-16');
    });

    it('should have background color classes', () => {
      const { container } = render(<Home />);
      const mainElement = container.querySelector('main');
      expect(mainElement?.className).toContain('bg-white');
      expect(mainElement?.className).toContain('dark:bg-black');
    });
  });
});
